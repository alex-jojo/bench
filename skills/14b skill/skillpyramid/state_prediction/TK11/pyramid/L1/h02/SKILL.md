---
name: state-prediction-tk11-h02
description: |
  Skill: Valve Action Rules from Trajectory H02 with Delta Application Delegation
---

# Valve Action Rules from Trajectory H02

## Purpose
Define valve-specific delta vectors for observed cases and delegate delta application to the shared valve-comparison-delta-application skill.

## When to Use
When processing valve actions from Trajectory H02 where specific delta vectors are defined for observed comparison cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for observed valve-comparison cases

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-case combination from predefined rules
4. [reuse skill: valve-comparison-delta-application | when: delta vector retrieved | provides: updated water levels with clamping]
5. Verify all tank levels are nonnegative through the shared skill's clamping behavior

## Verification
- Confirm the delta vector matches the valve-case combination from predefined rules
- Ensure the shared skill's output aligns with the documented behavior from Trajectory H02
- Verify all tank levels are nonnegative after application

## Constraints / Guardrails
- Only applies to observed cases in Trajectory H02
- Does not handle unobserved valve-comparison cases (e.g., V2 HIGH)
- Requires predefined delta vectors for the specific valve-case combination

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping through the shared skill
