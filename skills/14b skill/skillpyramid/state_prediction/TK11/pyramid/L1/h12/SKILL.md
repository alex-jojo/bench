---
name: state-prediction-tk11-h12
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (H12)
---

# Valve Action Effects Based on Tank Comparisons (H12)

## Purpose
Apply valve-specific delta vectors to water tanks based on observed comparison cases from trajectory H12, with nonnegative clamping.

## When to Use
When simulating valve actions (V1, V2, or V3) for trajectory H12, where specific delta vectors are defined for observed comparison cases (HIGH/LOW/EQUAL).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1, V2, or V3)
- Predefined delta vectors for H12's observed cases:
  - V2 (B vs C) - EQUAL: [A+1, B-1, C+0, D+1]
  - V2 (B vs C) - HIGH: [A+0, B+0, C+0, D-1]
  - V3 (C vs D) - LOW: [A+0, B+1, C+0, D+0]
  - V1 (A vs B) - HIGH: [A+0, B+1, C+0, D+0]

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Select the corresponding delta vector from H12's predefined cases
4. [reuse skill: valve-comparison-delta-application | when: valve action and comparison case | provides: updated tank levels]

## Verification
- Confirm the delta vector matches the observed case from H12
- Ensure all tank levels are nonnegative after application
- Verify the change aligns with H12's documented behavior for the specific case

## Constraints / Guardrails
- Only applies to the specific comparison cases observed in H12
- Does not handle unobserved cases (e.g., V2 when B < C)
- Assumes comparison cases are already determined based on H12's rules

## Output
Updated water levels [A', B', C', D'] after applying the H12-specific delta vector with clamping
