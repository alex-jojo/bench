---
name: state-prediction-tk07-h13
description: |
  Skill: Valve Behavior Inference from Trajectory H13 (with comparison state reuse)
---

# Valve Behavior Inference from Trajectory H13

## Purpose
Apply tank level changes based on valve-specific rules derived from observed comparison states (HIGH/EQUAL/LOW) between assigned tanks, using a reusable comparison state evaluator.

## When to Use
After evaluating the current comparison state for V1 (A-B), V2 (B-C), or V3 (C-D) using the valve-comparison-state-evaluator, to apply the corresponding level changes observed in H13.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)
- Precomputed comparison state (HIGH/EQUAL/LOW) for the valve via [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: tank comparison state]

## Workflow
1. **V3 (C & D comparison):**
   - [reuse skill: valve-comparison-state-evaluator | when: evaluating V3 state | provides: C-D comparison state]
   - **EQUAL (C = D):** Increases B by +1 and C by +1. *(Observed in steps 1 and 3 of H13)*
   - **HIGH (C > D):** Increases A by +1, decreases B by -1, and increases C by +1. *(Observed in steps 4 and 5 of H13)*
   - **LOW (C < D):** No evidence in H13; behavior unknown.
2. **V2 (B & C comparison):**
   - [reuse skill: valve-comparison-state-evaluator | when: evaluating V2 state | provides: B-C comparison state]
   - **HIGH (B > C):** Decreases C by -1. *(Observed in step 2 of H13)*
   - **EQUAL (B = C):** No evidence in H13; behavior unknown.
   - **LOW (B < C):** No evidence in H13; behavior unknown.
3. **V1 (A & B comparison):**
   - [reuse skill: valve-comparison-state-evaluator | when: evaluating V1 state | provides: A-B comparison state]
   - **LOW (A < B):** Decreases B by -1. *(Observed in step 6 of H13)*
   - **EQUAL (A = B):** No evidence in H13; behavior unknown.
   - **HIGH (A > B):** No evidence in H13; behavior unknown.

## Verification
- Confirm the valve-comparison-state-evaluator is called before applying any level changes.
- Validate that the observed H13 behaviors are applied only when their specific comparison states are detected.
- Ensure negative tank levels are clamped to zero after applying changes.

## Constraints / Guardrails
- Only applies rules explicitly validated in H13; unresolved cases require further testing.
- Does not handle simultaneous valve operations or edge cases outside H13's observed trajectory.

## Output
Modified water levels in tanks A, B, C, D after applying the valve-specific changes based on the evaluated comparison state.
