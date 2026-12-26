---
name: state-prediction-tk11-h05
description: |
  Skill: Valve Action Effects Based on Observations (Delegated Delta Application)
---

# Valve Action Effects Based on Observations

## Purpose
Determine valve-comparison cases (HIGH/LOW/EQUAL) and delegate delta application to the shared valve-comparison-delta-application skill, with special handling for unresolved V3 cases.

## When to Use
When executing valve actions (V1, V2, or V3) and observing water level changes in trajectory H05, particularly for V1 and V2 cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for V1 (EQUAL/LOW) and V2 (HIGH)

## Workflow
1. Identify valve and its assigned tanks:
   - V1: A-B
   - V2: B-C
   - V3: C-D
2. Compare assigned tanks to determine case (HIGH, LOW, EQUAL)
3. Select predefined delta vector based on valve-case combination:
   - V1 EQUAL: `[-1, +1, 0, 0]`
   - V1 LOW: `[+1, -1, 0, 0]`
   - V2 HIGH: `[0, 0, -1, 0]`
4. [reuse skill: valve-comparison-delta-application | when: valve-case and delta vector determined | provides: apply delta and clamp results]
5. For V3 cases, flag as unresolved and document inconsistencies (e.g., step 4 in H05)

## Verification
- Confirm valve-case matches predefined rules for V1/V2
- Validate delta vector is correctly selected and passed to shared skill
- Document unresolved V3 cases with observed discrepancies

## Constraints / Guardrails
- V3 behavior remains unverified due to conflicting observations
- Requires explicit delta vectors for V1/V2 cases
- Assumes comparison cases are already determined

## Output
Updated water levels [A', B', C', D'] after delta application via shared skill, with unresolved V3 cases explicitly noted
