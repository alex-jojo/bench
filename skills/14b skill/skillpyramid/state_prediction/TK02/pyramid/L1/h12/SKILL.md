---
name: state-prediction-tk02-h12
description: |
  Skill: Valve Action Effects from Trajectory H12 with Delta Application Delegation
---

# Valve Action Effects from Trajectory H12 with Delta Application Delegation

## Purpose
Apply valve-specific delta vectors to tank levels based on comparison states (HIGH/EQUAL/LOW) observed in trajectory H12, using a reusable delta application mechanism.

## When to Use
When executing valve actions from trajectory H12, where predefined delta rules are available for specific comparison cases (e.g., V1 HIGH, V2 EQUAL, V3 LOW).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (see Observed Rules)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve action requires delta application | provides: updated tank levels with clamping]
5. Verify that the delta vector matches the observed rules for H12
6. Clamp any resulting negative values to zero

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the delta vector was applied correctly to all four tanks
- Ensure negative levels are clamped to zero
- Cross-check with H12 citations for rule validity

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must match the specific rules observed in H12
- Unresolved cases (e.g., V1 EQUAL) must be explicitly flagged as untested
- Negative tank levels are not allowed (clamp to zero)

## Output
Updated water levels [A', B', C', D'] after applying the H12-specific delta vector and clamping negatives
