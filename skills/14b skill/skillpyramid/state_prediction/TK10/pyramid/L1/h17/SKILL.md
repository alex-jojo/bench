---
name: state-prediction-tk10-h17
description: |
  Skill: Valve Actions Based on Tank Comparison (Delegates to Shared Adjustment Logic)
---

# Valve Actions Based on Tank Comparison

## Purpose
Delegate tank comparison evaluation and level adjustment to the shared `tank-comparison-level-adjustment` skill, with notes on observed inconsistencies in specific cases.

## When to Use
When processing valve actions (V1, V2, or V3) and needing to apply level adjustments based on tank comparisons, while accounting for known edge cases.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve is opened | provides: updated tank levels based on comparison state]
2. Validate the output against trajectory-specific observations:
   - For V2 (B-C), note that step 4 shows an unexplained increase in C during a HIGH (B > C) state, which may require further validation.

## Verification
- Confirm that the shared skill's output matches expected behavior for most cases (H17 steps 1, 2, 3, 5).
- Flag step 4 (V2) as an unresolved discrepancy where C increased instead of B decreasing during a HIGH state.

## Constraints / Guardrails
- The shared skill must handle clamping levels to zero and applying valve-specific rules.
- Step 4's inconsistency (V2 HIGH → C increases) remains an open issue requiring investigation.

## Output
The updated water levels of all four tanks [A, B, C, D] after applying adjustments via the shared skill, with a note on the unresolved edge case.
