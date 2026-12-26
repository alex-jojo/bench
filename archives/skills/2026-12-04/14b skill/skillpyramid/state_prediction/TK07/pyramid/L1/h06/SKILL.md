---
name: state-prediction-tk07-h06
description: |
  Skill: Valve Effects Based on Tank Comparisons (Delegates to Evaluator)
---

# Valve Effects Based on Tank Comparisons

## Purpose
Apply specific water level changes to tanks based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks for a given valve, using a reusable comparison evaluator.

## When to Use
After determining the comparison state for V1 (A-B), V2 (B-C), or V3 (C-D) via the evaluator, to apply predefined level changes based on observed rules from H06.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)
- Comparison state (HIGH/EQUAL/LOW) for the valve, determined by [reuse skill: valve-comparison-state-evaluator | when: before applying valve action | provides: comparison state between assigned tanks]

## Workflow
1. Use [reuse skill: valve-comparison-state-evaluator | when: before applying valve action | provides: comparison state between assigned tanks] to determine the comparison state for the specified valve.
2. Apply the following changes based on the valve and comparison state:
   - **V1 (A-B comparison):**
     - If HIGH (A > B): Decrease B by 1, Increase C by 1.
     - If EQUAL (A = B): [Unresolved in H06 - no action defined].
     - If LOW (A < B): [Unresolved in H06 - no action defined].
   - **V2 (B-C comparison):**
     - If EQUAL (B = C): Decrease A by 1, Increase D by 1.
     - If HIGH (B > C): [Unresolved in H06 - no action defined].
     - If LOW (B < C): [Unresolved in H06 - no action defined].
   - **V3 (C-D comparison):**
     - If LOW (C < D): Decrease B by 1.
     - If EQUAL (C = D): [Unresolved in H06 - no action defined].
     - If HIGH (C > D): [Unresolved in H06 - no action defined].
3. Clamp any tank level below zero to zero after applying changes.
4. Apply all changes simultaneously across all four tanks.

## Verification
- Confirm the evaluator is called before applying valve actions.
- Validate that changes match H06 rules for resolved cases (e.g., V1 HIGH, V2 EQUAL, V3 LOW).
- Ensure negative levels are clamped to zero.

## Constraints / Guardrails
- Only applies rules explicitly observed in H06 (unresolved cases remain untested).
- Does not handle valve actions for unobserved comparison states.

## Output
Updated water levels in tanks A, B, C, D after applying valve-specific changes based on comparison state.
