# Parametric Bone Fixation Plate: Structural & Fatigue Optimization

## Overview

This project explores a simplified structural verification workflow for an orthopedic bone fixation plate using parametric CAD modeling and modular Python analysis.

A minimum viable Fusion 360 model was created consisting of a rectangular plate with two through-holes:
- One variable screw hole (design parameter)
- One constant auxiliary hole

The geometry was intentionally simplified to focus on structural reasoning, fatigue considerations, and computational decision-making rather than finalized implant features.

A modular Python toolkit was developed to evaluate the design under assumed physiological loading conditions.

---

## Engineering Objective

The goal of this project was to simulate early-stage R&D decision-making by determining:

- The effect of screw hole diameter on structural integrity
- Net-section reduction due to geometric discontinuities
- Combined axial and bending stress under load
- Stress concentration effects at the screw hole
- Static and fatigue safety factors
- Material tradeoff between Ti-6Al-4V and 316L stainless steel
- Maximum allowable hole diameter while maintaining Safety Factor ≥ 2

---

## Loading Assumptions

Applied loading:

- Axial tensile force: 300 N
- Bending moment: 1500 N·mm

Stress model assumptions:

- Linear elastic superposition of axial and bending stress
- Stress concentration factor (Kt = 3.0) applied to axial component
- Fatigue endurance limit approximated as a fraction of yield strength

---

## Materials Evaluated

### Ti-6Al-4V
- Yield strength ≈ 880 MPa
- Endurance ratio ≈ 0.5

### 316L Stainless Steel
- Yield strength ≈ 290 MPa
- Endurance ratio ≈ 0.4

Both static and fatigue safety factors were calculated for each configuration.

---

## Computational Workflow

### 1️. Baseline Structural Analysis

- Net cross-sectional area calculation
- Axial stress calculation
- Bending stress calculation
- Combined stress evaluation
- Static and fatigue safety factor computation

### 2️. Parametric Diameter Sweep

The primary screw hole diameter was varied across a defined range.

For each configuration:

- Net-section area was recalculated
- Combined stress was evaluated
- Static and fatigue safety factors were computed
- Governing constraint (static vs fatigue) was assessed

### 3️. Constraint-Based Optimization

The simulation automatically identifies the maximum hole diameter that satisfies:

**Safety Factor ≥ 2 (static AND fatigue)**

for each material.

---

## Project Structure

biomechanics.py — Mechanical equations and stress calculations  
control.py — Design parameters, loads, and material properties  
simulation.py — Diameter sweep, optimization, plotting, and CSV export  
main.py — Program entry point 
renders - mockup bone verification verification fixation plate created on autodesk. Some measurements for the simulation are taken from measurements taken from the "Measure" tool under Utilities

This separation keeps the mechanical physics independent from design inputs and simulation logic.

---

## How to Run

Run the program using:

python main.py

This generates:

- Safety factor vs hole diameter plot
- results.csv file containing full sweep data
- Maximum allowable diameter per material printed to console

---

## Engineering Insights

- Increasing hole diameter reduces net-section area and increases stress concentration effects
- Fatigue can become the governing constraint before static yielding
- Titanium permits significantly larger hole diameters compared to stainless steel under equivalent loading
- Parametric constraint-based analysis supports early-stage material and geometry tradeoff decisions

---

## Limitations

- Constant stress concentration factor assumed
- No screw preload modeled
- No shear stress component included
- No finite element validation performed
- Simplified rectangular cross-section
- Loading conditions assumed rather than derived from physiological datasets

This project represents an early-stage analytical screening tool rather than a finalized implant validation study.

---

## Skills Demonstrated

- Parametric CAD modeling (Fusion 360)
- Net-section structural analysis
- Fatigue-aware design evaluation
- Material tradeoff assessment
- Constraint-based optimization
- Modular Python architecture
- Engineering documentation

---

## Notes

This project reflects an early-stage R&D structural validation workflow focused on computational reasoning, engineering tradeoff analysis, and parametric optimization using a simplified but controlled geometry.
