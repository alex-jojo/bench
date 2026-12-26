---
name: state-prediction-tk02-h11
description: |
  Apply valve-specific delta rules from observed trajectory H11, delegating delta application to shared skill
---

# Valve Action Rules from Observed Trajectory H11

## Purpose
Apply predefined delta vectors for observed valve-comparison cases in trajectory H11, delegating core delta application and negative clamping to shared skill

## When to Use
When executing valve actions based on the specific rules derived from trajectory H11's observed scenarios (V3 EQUAL/HIGH, V1 EQUAL, V2 LOW)

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules for the valve and comparison case (from observed H11 trajectory)

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. [reuse skill: valve-delta-application | when: valve action | provides: delta application based on comparison state]
5. Verify the applied delta matches H11's predefined rules for this scenario

## Verification
- Confirm comparison case matches valve's connected tanks
- Verify delta vector used matches H11's predefined rules
- Ensure negative levels are clamped to zero via shared skill
- Confirm resulting state aligns with H11 trajectory examples

## Constraints / Guardrails
- Only use predefined delta rules from observed H11 trajectory
- Delta vectors must be explicitly defined for each valve-comparison case
- Negative tank levels are not allowed (clamped to zero via shared skill)
- Unresolved cases require explicit documentation and testing

## Output
Updated water levels [A', B', C', D'] after applying H11-specific delta rules through shared application logic
