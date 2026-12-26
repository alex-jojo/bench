---
name: state-prediction-tk07-h03
description: |
  Skill: Valve Action Rules from Trajectory H03 (with comparison state reuse)
---

# Valve Action Rules from Trajectory H03

## Purpose
Apply specific tank level changes based on valve actions and comparison states between assigned tanks, using a reusable comparison state evaluator.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to apply level changes based on the comparison state between assigned tanks.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: evaluating valve action conditions | provides: comparison state (HIGH/EQUAL/LOW)]
2. Based on the returned comparison state and valve type, apply the following rules:
   - **V1 (A-B):** 
     - If state is LOW (A < B): Decrease B by 1
   - **V2 (B-C):** 
     - If state is HIGH (B > C): Decrease C by 1
   - **V3 (C-D):** 
     - If state is EQUAL (C == D): Increase B by 1 and C by 1
     - If state is LOW (C < D): No change
3. Clamp all tank levels to zero if any would go negative.
4. Apply all changes simultaneously across all four tanks.

## Verification
- Confirm the comparison state is correctly evaluated using the shared evaluator.
- Verify that the specified tank level changes match the rules for the observed comparison state.
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applies rules for tested scenarios (untested cases remain undefined).
- Does not handle unobserved valve behaviors (e.g., V3 when C > D).

## Output
Resulting water levels in tanks A, B, C, D after applying the valve action based on the comparison state.
