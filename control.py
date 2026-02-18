# ==========================
# GEOMETRY
# ==========================

plate_width_mm = 10
plate_thickness_mm = 8

small_hole_diameter_mm = 2

# ==========================
# LOADING
# ==========================

applied_force_N = 300
applied_bending_moment_Nmm = 1500

# ==========================
# STRESS CONCENTRATION
# ==========================

kt_large_hole = 3.0

# ==========================
# MATERIALS
# ==========================

materials = {
    "Ti-6Al-4V": {
        "yield_strength": 880,
        "fatigue_ratio": 0.5
    },
    "316L Stainless": {
        "yield_strength": 290,
        "fatigue_ratio": 0.4
    }
}

# ==========================
# DESIGN REQUIREMENT
# ==========================

required_safety_factor = 2.0

# ==========================
# SWEEP SETTINGS
# ==========================

min_diameter_mm = 2
max_diameter_mm = 12
num_points = 100
