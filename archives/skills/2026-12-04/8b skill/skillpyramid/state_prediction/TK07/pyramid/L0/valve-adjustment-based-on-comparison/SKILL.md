---
name: valve-adjustment-based-on-comparison
description: |
  Applies tank level adjustments based on pairwise comparisons between connected valves (V1-V3), with simultaneous changes and zero-clamping constraints.
---

# Valve Adjustment Based on Tank Comparison

## Purpose
Applies conditional level changes to tanks based on the comparison (HIGH, EQUAL, LOW) between connected tanks for each valve. Changes are applied simultaneously across all four tanks, with levels clamped to zero if negative.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Compare connected tanks**: Determine the comparison result (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.
2. **Apply changes**: Based on the comparison and valve, apply the specified level adjustments to all four tanks:
   - **V1 (A & B)**:
     - HIGH (A > B): B decreases by 1, C increases by 1
     - EQUAL (A = B): A and B increase by 1, C and D decrease by 1
     - LOW (A < B): A increases by 1, B decreases by 1
   - **V2 (B & C)**:
     - HIGH (B > C): C decreases by 1, B increases by 1
     - EQUAL (B = C): A decreases by 1, D increases by 1
     - LOW (B < C): B increases by 1, C decreases by 1
   - **V3 (C & D)**:
     - HIGH (C > D): D decreases by 1, C increases by 1
     - EQUAL (C = D): C increases by 1, D decreases by 1
     - LOW (C < D): C increases by 1, D decreases by 1
3. **Clamp levels**: Set any negative tank level to zero.
4. **Return new levels**: Output the adjusted [A, B, C, D] after all changes.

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
