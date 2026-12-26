---
name: state-prediction-tk11-h08
description: |
  Skill: Valve Action Rules from Trajectory H08 with Delta Application Delegation
---

# Valve Action Rules from Trajectory H08

## Purpose
Define valve-specific delta vectors for water level changes based on tank comparison cases, delegating the actual delta application to a shared reusable skill.

## When to Use
When executing valve actions (V1, V2, V3) from Trajectory H08 and observing known comparison cases (HIGH, EQUAL, LOW) between connected tanks.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for valve-comparison cases (see "Workflow" section)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-case combination from predefined rules
4. [reuse skill: valve-comparison-delta-application | when: valve action and comparison case | provides: delta application with clamping]
5. Document unresolved cases (e.g., V2 EQUAL/LOW, V3 EQUAL/LOW) requiring further testing

## Verification
- Confirm the delta vector matches the valve-case combination from predefined rules
- Ensure all tank levels are nonnegative after applying the shared delta application skill
- Verify unresolved cases are explicitly noted and tested separately

## Constraints / Guardrails
- Requires predefined delta vectors for observed valve-case combinations
- Does not handle unobserved cases (e.g., V2 EQUAL/LOW, V3 EQUAL/LOW)
- Assumes comparison cases are already determined through prior analysis

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping, or unresolved case documentation if applicable
