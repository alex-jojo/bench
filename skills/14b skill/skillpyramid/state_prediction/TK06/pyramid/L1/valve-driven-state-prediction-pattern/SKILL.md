---
name: valve-driven-state-prediction-pattern
description: |
  Abstract pattern for predicting tank level changes based on valve actions and tank comparisons
---

# Valve-Driven State Prediction Based on Tank Comparisons

## Purpose
Capture the general schema for predicting tank level changes when a valve is opened, based on the comparison state of its connected tanks (HIGH, EQUAL, LOW).

## When to Use
When analyzing valve operations that modify tank levels through predefined rules tied to tank comparisons (A-B for V1, B-C for V2, C-D for V3).

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Comparison state of connected tanks (HIGH, EQUAL, LOW)

## Workflow
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the connected tanks to determine their relationship (HIGH, EQUAL, LOW)
3. Apply predefined delta changes to all tanks based on the comparison state and valve
4. Clamp any negative tank levels to zero after applying changes

## Verification
Confirm that the predicted tank levels match the observed changes in at least one trajectory for the specific valve-comparison state combination.

## Constraints / Guardrails
- Exact delta changes vary per valve and comparison state (require lower-level skills for specifics)
- Changes apply simultaneously to all tanks, not just the connected ones
- Negative levels are clamped to zero
- Some valve-comparison state combinations remain untested in available trajectories

## Output
Predicted tank levels [A', B', C', D'] after applying the valve's effect based on the comparison state of its connected tanks.
