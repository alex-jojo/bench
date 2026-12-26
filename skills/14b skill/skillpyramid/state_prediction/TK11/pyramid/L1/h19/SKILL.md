---
name: state-prediction-tk11-h19
description: |
  Skill: Valve Action Rules from Trajectory H19 (with delta application reuse)
---

# Valve Action Rules from Trajectory H19

## Purpose
Apply trajectory-specific delta vectors for valve actions (V1, V2, V3) based on tank comparison cases (HIGH/LOW/EQUAL), reusing a shared delta application mechanism.

## When to Use
When executing valve actions from Trajectory H19, where specific delta rules are defined for observed cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vector for the valve-case combination (from H19's rules)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-case combination from H19's rules
4. [reuse skill: valve-comparison-delta-application | when: applying delta vector | provides: updated water levels with clamping]
5. Verify the result matches H19's documented behavior for the case

## Verification
- Confirm the delta vector matches H19's documented rules for the valve-case
- Ensure all tank levels are nonnegative after application via the shared skill
- Validate the change aligns with observed transitions in H19

## Constraints / Guardrails
- Only supports cases explicitly documented in H19 (unresolved cases remain hypothetical)
- Requires predefined delta vectors for the specific valve-case combination
- Assumes comparison cases are already determined
- Relies on the shared skill's nonnegative clamping behavior

## Output
Updated water levels [A', B', C', D'] after applying H19's trajectory-specific delta vector with nonnegative clamping
