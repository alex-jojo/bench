---
name: state-prediction-tk11-h15
description: |
  Skill: Valve Action Rules from Trajectory H15 with Delta Application Delegation
---

# Valve Action Rules from Trajectory H15

## Purpose
Select trajectory-specific delta vectors for valve actions (V1, V2) based on comparison cases and delegate application to shared delta logic.

## When to Use
When executing valve actions (V1, V2) from trajectory H15, where specific delta vectors are defined for observed comparison cases.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1 or V2)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Select the predefined delta vector for the valve-case combination:
   - V1 (A-B comparison): [LOW → [+1, -1, 0, 0]]
   - V2 (B-C comparison): [HIGH → [0, 0, 0, -1]]
4. [reuse skill: valve-comparison-delta-application | when: valve-case combination | provides: updated water levels with clamping]

## Verification
- Confirm the correct delta vector is selected for the valve-case combination
- Ensure the shared skill is called with the selected delta vector
- Validate output levels match trajectory H15's observed behavior after clamping

## Constraints / Guardrails
- Only applies to observed cases in trajectory H15 (V1 LOW, V2 HIGH)
- Does not handle untested cases (V1 EQUAL/HIGH, V2 EQUAL/LOW, V3)
- Assumes predefined delta vectors are correctly specified in step 3

## Output
Updated water levels [A', B', C', D'] after applying trajectory-specific delta vectors with clamping
