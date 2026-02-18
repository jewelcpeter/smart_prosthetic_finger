from simulation import run_simulation, plot_results, export_results


if __name__ == "__main__":

    diameters, results, allowable = run_simulation()

    print("\nBONE FIXATION PLATE OPTIMIZATION")
    print("----------------------------------------")

    for material, diameter in allowable.items():

        if diameter:
            print(f"{material}: "
                  f"Max allowable hole diameter "
                  f"(SF ≥ 2 static & fatigue) = "
                  f"{diameter:.2f} mm")
        else:
            print(f"{material}: No safe diameter in range.")

    export_results(diameters, results)

    print("\nFull sweep results exported to results.csv")

    plot_results(diameters, results)
