---
name: state-prediction-tk07-h11
description: |
  Applies tank level changes for V1 (A-B), V2 (B-C), or V3 (C-D) based on pre-defined rules for HIGH/EQUAL/LOW comparison states, using a reusable evaluator for comparison logic.
---

# Valve Action Applier (H11)

## Purpose
Apply specific tank level changes for V1, V2, or V3 based on comparison states (HIGH/EQUAL/LOW) between assigned tanks, using a reusable comparison evaluator.

## When to Use
After determining the comparison state for a valve via [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state], to apply the corresponding tank level changes.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)
- Comparison state (HIGH/EQUAL/LOW) for the valve's assigned tanks

## Workflow
1. [reuse skill: valve-comparison-state-evaluator | when: valve action | provides: comparison state]
2. Based on the valve and comparison state, apply the following changes:
   - **V1 (A-B):**
     - HIGH: B decreases by 1, C increases by 1
     - EQUAL/LOW: No defined action (unresolved case)
   - **V2 (B-C):**
     - HIGH: C decreases by 1
     - EQUAL/LOW: No defined action (unresolved case)
   - **V3 (C-D):**
     - EQUAL: B and C increase by 1 each
     - HIGH: A increases by 1, B decreases by 1, C increases by 1
     - LOW: No defined action (unresolved case)
3. Clamp any negative tank levels to 0 after applying changes.

## Verification
- Confirm the correct comparison state was evaluated by the reused skill.
- Validate that changes match the defined rules for the valve and state.
- Ensure negative levels are clamped to 0.

## Constraints / Guardrails
- Only applies to valves V1, V2, or V3.
- Does not handle unresolved cases (LOW/EQUAL for V1/V2, LOW for V3).
- Requires explicit comparison state input from the evaluator.

## Output
Updated water levels in tanks A, B, C, D after applying valve-specific changes, with negative values clamped to 0.
