---
name: state-prediction-tk07-h20
description: |
  Provisional Skill for Valve Actions with Delegated Comparison Logic
---

# Provisional Skill for Valve Actions

## Purpose
Apply valve-specific level changes based on pre-defined rules for observed comparison states, delegating comparison evaluation to a dedicated skill.

## When to Use
When executing a valve action (V1, V2, or V3) and the current tank levels match the observed conditions for which behavior is defined.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)
- [reuse skill: valve-comparison-state-evaluator | when: determining comparison state | provides: HIGH/EQUAL/LOW for assigned tanks]

## Workflow
1. Use the valve-comparison-state-evaluator to determine the comparison state (HIGH/EQUAL/LOW) for the assigned tanks of the specified valve.
2. Apply the following rules based on the evaluated state:
   - **V1 (A-B comparison):** 
     - If HIGH (A > B): Decrease B by 1, increase C by 1.
     - *Evidence:* Trajectory H20, step 2 (before [9,4,4,7] → after [9,3,5,7]).
   - **V2 (B-C comparison):** 
     - If EQUAL (B = C): Decrease A by 1, increase D by 1.
     - *Evidence:* Trajectory H20, step 1 (before [10,4,4,6] → after [9,4,4,7]).
     - If LOW (B < C): Decrease A by 1, increase B by 1, decrease C by 1.
     - *Evidence:* Trajectory H20, step 3 (before [9,3,5,7] → after [8,4,4,7]).
   - **V3 (C-D comparison):** 
     - If LOW (C < D): Decrease B by 1.
     - *Evidence:* Trajectory H20, steps 4–7 (e.g., before [8,4,4,7] → after [8,3,4,7]).
3. Clamp any negative tank levels to zero.
4. Apply all changes simultaneously across all four tanks.

## Verification
- Confirm the valve-comparison-state-evaluator is called before applying actions.
- Validate that tank level changes match the observed rules for tested comparison states.
- Ensure negative values are clamped to zero.

## Constraints / Guardrails
- Only applies rules for observed comparison states (HIGH/EQUAL/LOW) with documented evidence.
- Does not assume behavior for untested cases (e.g., V1 when A = B, V2 when B > C, V3 when C = D or C > D).
- Requires simultaneous application of all changes to avoid intermediate state inconsistencies.

## Output
Final water levels in tanks A, B, C, D after applying the valve action, with negative values clamped to zero.
