---
name: state-prediction-tk07-h02
description: |
  Skill: Valve Action Rules from Trajectory H02 (with comparison state reuse)
---

# Valve Action Rules from Trajectory H02

## Purpose
Apply specific water level changes to tanks based on the comparison state (HIGH/EQUAL/LOW) of assigned tanks for V1 (A-B), V2 (B-C), or V3 (C-D), using a reusable comparison state evaluator.

## When to Use
After determining the comparison state for a valve via [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state], apply the corresponding tank level changes based on the observed state.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. Use [reuse skill: valve-comparison-state-evaluator | when: valve action preparation | provides: comparison state] to determine the comparison state (HIGH/EQUAL/LOW) for the specified valve's assigned tanks.
2. **V1 (A-B):**
   - **LOW (A < B):** Decrease B by 1 (e.g., [8,9,3,3] → [8,8,3,3]).
   - **EQUAL (A = B):** Increase A and B by 1, decrease D by 1 (e.g., [8,8,3,3] → [9,9,3,2]).
   - **HIGH (A > B):** [Unresolved case - no observed behavior].
3. **V2 (B-C):**
   - **HIGH (B > C):** Decrease C by 1 (e.g., [8,9,4,3] → [8,9,3,3]).
   - **EQUAL (B = C):** [Unresolved case - no observed behavior].
   - **LOW (B < C):** [Unresolved case - no observed behavior].
4. **V3 (C-D):**
   - **EQUAL (C = D):** Increase C by 1 (e.g., [8,8,3,3] → [8,9,4,3]).
   - **HIGH (C > D):** Increase A by 1, decrease B by 1, increase C by 1 (e.g., [10,10,3,1] → [11,9,4,1]).
   - **LOW (C < D):** [Unresolved case - no observed behavior].
5. **Apply changes simultaneously across all tanks**, clamping negative values to zero.

## Verification
- Confirm the comparison state was evaluated using [reuse skill: valve-comparison-state-evaluator].
- Validate that changes are applied to all tanks simultaneously, with no intermediate states.
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applicable when the comparison state is already determined via [reuse skill: valve-comparison-state-evaluator].
- Unresolved cases (marked as such) require further observation and validation.
- Changes to non-connected tanks (e.g., V1 affecting D) are inferred from trajectory data and must be validated in future cases.

## Output
Updated water levels in tanks A, B, C, D after applying valve-specific changes based on the comparison state.
