---
name: state-prediction-tk02-h08
description: |
  Skill: Valve Action Rules from Observed Trajectory H08
---

# Valve Action Rules from Observed Trajectory H08

## Purpose
Apply H08-specific delta rules to determine valve effects, delegating core delta application to the shared valve-delta-application mechanism.

## When to Use
When executing valve actions (V1, V2, or V3) in the context of trajectory H08, where specific delta rules have been validated through observation.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Select the H08-specific delta vector based on the comparison case:
   - For V1 (A-B): Use `[+1, 0, 0, 0]` when A is LOW
   - For V2 (B-C): Use `[-1, +1, 0, +1]` when B is LOW
   - For V3 (C-D): Use `[0, 0, +1, 0]` when C is HIGH
5. [reuse skill: valve-delta-application | when: applying delta | provides: tank level update]
   - Pass the selected delta vector to the shared skill

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the H08-specific delta vector was selected correctly
- Ensure the shared skill was called with the correct delta vector

## Constraints / Guardrails
- Only applies to tested comparison cases from H08 (unresolved cases remain untested)
- Delta vectors are fixed per valve and comparison case
- Negative tank levels are clamped to zero via the shared skill

## Output
Updated water levels [A', B', C', D'] after applying H08-specific delta rules through the shared valve-delta-application mechanism
