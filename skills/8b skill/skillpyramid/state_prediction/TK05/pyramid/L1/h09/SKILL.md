---
name: state-prediction-tk05-h09
description: |
  Defines valve-specific adjustment rules while reusing tank-comparison-adjustment for core comparison logic
---

# Valve Effects Based on Comparison

## Purpose
Applies specific valve adjustment rules (V1, V2, V3) while reusing the tank-comparison-adjustment skill for comparison-based level changes.

## When to Use
- When simulating valve effects in a tank system with defined comparison-based adjustment rules.
- After determining the HIGH/EQUAL/LOW comparison between connected tanks.

## Inputs / Expected Context
- Current levels of tanks A, B, C, D.
- The valve (V1, V2, V3) being opened.
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks.

## Workflow
1. **Determine Comparison**: [reuse skill: tank-comparison-adjustment | when: valve opens and comparison is determined | provides: tank level adjustments based on pairwise comparisons] to get the comparison result (HIGH/EQUAL/LOW) between the valve's connected tanks.
2. **Apply Valve Rules**:
   - **V1 (A & B)**:
     - HIGH (A > B): A decreases by 1, B increases by 1.
     - LOW (A < B): A decreases by 1, B remains unchanged.
     - EQUAL (A = B): No change.
   - **V2 (B & C)**:
     - EQUAL (B = C): C increases by 1.
     - LOW (B < C): B decreases by 1, C increases by 1.
     - HIGH (B > C): B decreases by 1, C increases by 1.
   - **V3 (C & D)**:
     - EQUAL (C = D): D increases by 1.
     - LOW (C < D): D increases by 1.
     - HIGH (C > D): D increases by 1 (untested, inferred from LOW behavior).
3. **Simultaneous Changes**: Apply all adjustments from step 2 to the relevant tanks.
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.

## Verification
- Confirm that all adjustments are applied simultaneously and based on the comparison result.
- Validate that valve-specific rules override the shared comparison logic for tank changes.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- V3's HIGH case behavior is untested and may require additional validation.

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
