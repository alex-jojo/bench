---
name: valve-action-abstraction-tk01
description: |
  Abstract skill for predicting tank level changes based on valve and comparison state
---

# Valve Action Abstraction Based on Tank Comparisons

## Purpose
Determine tank level changes when a valve is opened, based on the comparison state (HIGH, EQUAL, LOW) between its assigned tanks.

## When to Use
When a specific valve (V1, V2, or V3) is activated and the current tank levels need to be updated based on pairwise comparisons between assigned tanks.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Activated valve (V1, V2, or V3)
- Comparison state between assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. Identify the valve's assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Compare the assigned tanks to determine their relationship (HIGH, EQUAL, LOW)
3. Apply the valve's specific change pattern for the detected comparison state:
   - Changes may affect local (assigned) tanks or non-local tanks
   - Negative level adjustments are clamped to zero
4. Update all tank levels simultaneously based on the determined changes

## Verification
- Confirm that the applied changes match the expected pattern for the valve and comparison state
- Ensure no tank level falls below zero after adjustments

## Constraints / Guardrails
- Only the specified valve is activated (others remain inactive)
- Changes are applied atomically to all affected tanks
- Unobserved comparison states (e.g., EQUAL for V1/V2/V3) may require additional validation

## Output
Predicted tank levels [A', B', C', D'] after applying the valve's action based on the comparison state between assigned tanks.
