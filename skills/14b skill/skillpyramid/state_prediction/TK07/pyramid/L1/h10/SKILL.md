---
name: state-prediction-tk07-h10
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Delegated to Evaluator)
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply specific tank level changes based on the comparison state (HIGH/EQUAL/LOW) of assigned tanks for a given valve, using a delegated evaluator for state determination.

## When to Use
Use [reuse skill: valve-comparison-state-evaluator | when: evaluating tank relations | provides: HIGH/EQUAL/LOW state] to determine the comparison state before applying valve-specific level changes for V1, V2, or V3.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. **Determine Comparison State:** Use [reuse skill: valve-comparison-state-evaluator | when: evaluating tank relations | provides: HIGH/EQUAL/LOW state] to get the comparison state between the assigned tanks for the specified valve.

2. **V3 (C-D):**
   - If state is LOW (C < D): Decrease B by 1 (e.g., [10,3,7,8] → [10,2,7,8]).
   - If state is EQUAL (C = D): Increase B and C by 1 (e.g., [10,1,8,8] → [10,2,9,8]).
   - If state is HIGH (C > D): Increase A by 1, decrease B and C by 1 (e.g., [10,2,9,8] → [11,1,10,8]).

3. **V1 (A-B):**
   - If state is HIGH (A > B): Decrease B by 1, increase C by 1 (e.g., [10,3,7,8] → [10,1,8,8]).

4. **Post-Change Clamp:** Ensure all tank levels remain ≥ 0 after applying changes.

## Verification
- Confirm the evaluator's state output matches the actual tank levels.
- Validate that changes align with the observed patterns in trajectory H10.
- Ensure negative levels are clamped to 0.

## Constraints / Guardrails
- Only applies to V1, V2, or V3 valves.
- Unresolved cases for V1 (EQUAL/LOW) and V2 (all states) remain untested.

## Output
Updated water levels in tanks A, B, C, D after applying valve action based on the comparison state.
