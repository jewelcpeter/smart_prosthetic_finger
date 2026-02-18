import numpy as np
import matplotlib.pyplot as plt
import csv
import control
from biomechanics import combined_stress, safety_factor


def run_simulation():

    diameters = np.linspace(
        control.min_diameter_mm,
        control.max_diameter_mm,
        control.num_points
    )

    results = {}
    allowable = {}

    for material_name, props in control.materials.items():

        yield_strength = props["yield_strength"]
        fatigue_ratio = props["fatigue_ratio"]
        endurance_strength = yield_strength * fatigue_ratio

        static_sf_list = []
        fatigue_sf_list = []

        max_valid = None

        for d in diameters:

            try:
                stress = combined_stress(
                    control.applied_force_N,
                    control.applied_bending_moment_Nmm,
                    control.plate_width_mm,
                    control.plate_thickness_mm,
                    d,
                    control.small_hole_diameter_mm,
                    control.kt_large_hole
                )

                static_sf = safety_factor(yield_strength, stress)
                fatigue_sf = safety_factor(endurance_strength, stress)

            except ValueError:
                static_sf = 0
                fatigue_sf = 0

            static_sf_list.append(static_sf)
            fatigue_sf_list.append(fatigue_sf)

            if (static_sf >= control.required_safety_factor and
                    fatigue_sf >= control.required_safety_factor):
                max_valid = d

        results[material_name] = {
            "static": static_sf_list,
            "fatigue": fatigue_sf_list
        }

        allowable[material_name] = max_valid

    return diameters, results, allowable


def export_results(diameters, results, filename="results.csv"):

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Material",
            "Hole Diameter (mm)",
            "Static Safety Factor",
            "Fatigue Safety Factor"
        ])

        for material_name, data in results.items():
            static_list = data["static"]
            fatigue_list = data["fatigue"]

            for i in range(len(diameters)):
                writer.writerow([
                    material_name,
                    diameters[i],
                    static_list[i],
                    fatigue_list[i]
                ])


def plot_results(diameters, results):

    plt.figure()

    for material_name, data in results.items():
        plt.plot(diameters, data["static"],
                 label=f"{material_name} (Static)")
        plt.plot(diameters, data["fatigue"],
                 linestyle='--',
                 label=f"{material_name} (Fatigue)")

    plt.axhline(control.required_safety_factor,
                linestyle=':',
                label="Required SF")

    plt.xlabel("Large Hole Diameter (mm)")
    plt.ylabel("Safety Factor")
    plt.title("Safety Factor vs Hole Diameter")
    plt.legend()
    plt.grid(True)
    plt.show()
