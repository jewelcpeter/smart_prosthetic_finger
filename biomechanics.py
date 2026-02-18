import math


def net_cross_sectional_area(width, thickness,
                             large_diameter,
                             small_diameter):
    """
    Returns net cross-sectional area (mm^2)
    """
    gross_area = width * thickness

    large_area = math.pi * (large_diameter / 2) ** 2
    small_area = math.pi * (small_diameter / 2) ** 2

    net_area = gross_area - large_area - small_area

    if net_area <= 0:
        raise ValueError("Invalid geometry: net area became zero or negative.")

    return net_area


def axial_stress(force, area):
    """
    Returns axial stress (MPa)
    """
    return force / area


def bending_stress(moment, width, thickness):
    """
    Returns bending stress (MPa)
    """
    I = (width * thickness ** 3) / 12
    c = thickness / 2
    return (moment * c) / I


def combined_stress(force, moment,
                    width, thickness,
                    large_diameter,
                    small_diameter,
                    kt):
    """
    Returns combined stress including stress concentration (MPa)
    """

    area = net_cross_sectional_area(
        width, thickness,
        large_diameter, small_diameter
    )

    sigma_axial = axial_stress(force, area)
    sigma_bending = bending_stress(moment, width, thickness)

    sigma_local = sigma_axial * kt

    return sigma_local + sigma_bending


def safety_factor(strength, applied):
    """
    Returns safety factor
    """
    return strength / applied
