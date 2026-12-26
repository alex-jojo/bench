---
name: valve-effect-determination-based-on-tank-comparison
description: |
  Predicts tank levels after a single valve opens based on comparisons between assigned tanks (A/B for V1, B/C for V2, C/D for V3). Effects depend on whether the left tank is higher, equal, or lower than the right.
---

# Valve Effect Determination Based on Tank Comparison

## Purpose
Determine the resulting water levels in all four tanks after a single valve opens, based on comparisons between its assigned tanks.

## When to Use
- When a valve (V1, V2, or V3) is opened exactly once.
- When the comparison between assigned tanks (A/B, B/C, or C/D) determines the valve's effect.

## Inputs / Expected Context
- Current water levels of tanks A, B, C, D (nonnegative integers).
- The specific valve to open (V1, V2, or V3).
- The comparison between the valve's assigned tanks (HIGH, EQUAL, or LOW).

## Workflow
1. **Compare Assigned Tanks**: Determine the relationship between the two tanks the valve is assigned to.
   - HIGH: Left tank > Right tank.
   - EQUAL: Left tank = Right tank.
   - LOW: Left tank < Right tank.
2. **Apply Valve Effect**:
   - **V1 (A/B)**:
     - HIGH (A > B): A increases by 1, B remains unchanged.
     - EQUAL (A = B): A decreases by 1, B remains unchanged, C increases by 1.
     - LOW (A < B): B increases by 1, A remains unchanged.
   - **V2 (B/C)**:
     - HIGH (B > C): B decreases by 1, C increases by 1.
     - EQUAL (B = C): B and C both increase by 1.
     - LOW (B < C): D increases by 1, B and C remain unchanged.
   - **V3 (C/D)**:
     - HIGH (C > D): D increases by 1, C remains unchanged.
     - EQUAL (C = D): D increases by 1, C remains unchanged.
     - LOW (C < D): C increases by 1, D decreases by 1.
3. **Apply Changes Simultaneously**: Adjust all affected tanks by the determined values.
4. **Clamp to Zero**: If any tank level drops below zero, set it to zero.

## Verification
- Check that only the assigned tanks are modified based on the comparison.
- Ensure all changes are applied simultaneously and correctly.
- Validate that tank levels do not go below zero.

## Constraints / Guardrails
- Only one valve can be active at a time.
- Changes are applied based on the comparison between assigned tanks, not other tanks.
- Conflicting or untested cases (e.g., V2's LOW effect on D) are noted as unresolved.

## Output
- Updated water levels for all four tanks after the valve opens, with no negative values.
