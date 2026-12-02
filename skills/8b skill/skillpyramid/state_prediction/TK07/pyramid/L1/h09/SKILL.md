---
name: state-prediction-tk07-h09
description: |
  Applies tank level adjustments based on pairwise comparisons between connected valves (V1-V3), reusing shared atomic capabilities for all comparison states.
---

# Valve Adjustment Based on Tank Comparisons (H09 Specific)

## Purpose
Applies tank level adjustments based on pairwise comparisons between connected valves (V1-V3), reusing the shared atomic skill for all comparison states while maintaining unique context for specific valve behaviors.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known.
- For all comparison types (HIGH, EQUAL, LOW) across all valves.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Compare connected tanks**: Determine the comparison result (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.
2. **Apply changes**:
   - **V1 (A & B)**:
     - [reuse skill: valve-adjustment-based-on-comparison | when: HIGH (A > B) | provides: B decreases by 1, C increases by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: EQUAL (A = B) | provides: A and B increase by 1, C and D decrease by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: LOW (A < B) | provides: A increases by 1, B decreases by 1]
   - **V2 (B & C)**:
     - [reuse skill: valve-adjustment-based-on-comparison | when: HIGH (B > C) | provides: C decreases by 1, B increases by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: EQUAL (B = C) | provides: A decreases by 1, D increases by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: LOW (B < C) | provides: B increases by 1, C decreases by 1]
   - **V3 (C & D)**:
     - [reuse skill: valve-adjustment-based-on-comparison | when: HIGH (C > D) | provides: D decreases by 1, C increases by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: EQUAL (C = D) | provides: C increases by 1, D decreases by 1]
     - [reuse skill: valve-adjustment-based-on-comparison | when: LOW (C < D) | provides: C increases by 1, D decreases by 1]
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
