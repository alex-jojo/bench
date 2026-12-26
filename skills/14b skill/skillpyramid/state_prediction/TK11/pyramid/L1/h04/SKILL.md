---
name: state-prediction-tk11-h04
description: |
  Skill: Valve Action Rules from Trajectory H04 with Delta Reuse
---

# Valve Action Rules from Trajectory H04

## Purpose
Apply valve-specific delta vectors to water tanks based on observed comparison cases (HIGH/LOW/EQUAL) for trajectory H04, using a reusable delta application mechanism.

## When to Use
When executing a valve action (V1, V2, or V3) on trajectory H04 with known comparison cases between connected tanks.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for observed valve-comparison cases (HIGH/LOW/EQUAL)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-case determined | provides: updated water levels with clamping]
4. Document unresolved cases where no delta vector is defined for the valve-comparison case

## Verification
- Confirm the valve-comparison case matches documented rules for H04
- Validate that the reuse reference applies the correct delta vector for observed cases
- Ensure unresolved cases are explicitly noted and not applied

## Constraints / Guardrails
- Only applies to observed cases with defined delta vectors (see "Unresolved Cases" section)
- Does not handle unobserved or conflicting cases
- Assumes comparison cases are determined independently

## Output
Updated water levels [A', B', C', D'] after applying the valve-specific delta vector with nonnegative clamping, or explicit note for unresolved cases
```

--- 

**Unresolved Cases:**
- **V1 (A-B):** No evidence for `EQUAL` (A = B).
- **V2 (B-C):** No evidence for `HIGH` (B > C) or `EQUAL` (B = C).
- **V3 (C-D):** No evidence for `HIGH` (C > D).
