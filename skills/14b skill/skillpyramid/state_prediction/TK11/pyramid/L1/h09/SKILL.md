---
name: state-prediction-tk11-h09
description: |
  **Skill: Valve Action Patterns from Trajectory H09**
---

# Valve Action Patterns from Trajectory H09

## Purpose
Apply observed delta vectors for V2 (B-C) and V3 (C-D) based on comparison cases, delegating core delta application to a shared reusable skill.

## When to Use
When executing valve actions from trajectory H09 where:
- V2 (B-C) is in LOW case
- V3 (C-D) is in EQUAL, HIGH, or LOW case

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V2 or V3)

## Workflow
1. Identify the valve's assigned tanks (V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-case combination matches | provides: delta vector application with clamping]
4. Clamp results to zero if negative (handled automatically by shared skill)

## Verification
- Confirm delta vector matches observed case for V2/V3
- Ensure all tank levels are nonnegative after application
- Verify behavior aligns with H09 trajectory evidence

## Constraints / Guardrails
- Only supports observed cases from H09 (V2: LOW; V3: EQUAL/HIGH/LOW)
- Requires predefined delta vectors for these specific cases (internal logic)
- Does not handle unobserved cases (V2: EQUAL/HIGH; V1: all cases)

## Output
Updated water levels [A', B', C', D'] after applying trajectory-specific delta vectors with clamping
