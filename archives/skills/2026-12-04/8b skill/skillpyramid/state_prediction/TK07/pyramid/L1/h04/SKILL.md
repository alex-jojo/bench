---
name: state-prediction-tk07-h04
description: |
  Predicts tank levels after valve activation using standardized comparison-based adjustments from shared logic.
---

# Valve Effects Based on Tank Comparisons

## Purpose
Predicts tank levels after opening a valve (V1-V3) by applying standardized comparison-based adjustments from the shared valve adjustment logic.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state (HIGH/EQUAL/LOW) is known.
- For all comparison types across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Determine comparison**: Identify the comparison state (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.
2. [reuse skill: valve-adjustment-based-on-comparison | when: valve comparison known | provides: simultaneous tank adjustments]
3. **Return new levels**: Output the adjusted [A, B, C, D] after applying the shared adjustment logic.

## Verification
- Confirm the comparison result matches the valve's connected tanks.
- Ensure all changes are applied simultaneously.
- Validate that no tank level is below zero.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Changes apply to all four tanks, even if not directly connected to the valve.
- Zero-clamping is mandatory for all tanks.
- Comparison results must be HIGH, EQUAL, or LOW.

## Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes.
