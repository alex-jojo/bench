---
name: state-prediction-tk02-h04
description: |
  Apply valve-specific delta rules from Trajectory H04 using shared delta application logic
---

# Valve Action Rules from Trajectory H04

## Purpose
Apply predefined delta vectors from Trajectory H04 to tank levels based on comparison states between connected tanks for a specified valve

## When to Use
When executing valve actions from Trajectory H04 (V1, V2, or V3) with known delta rules for specific comparison cases

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Predefined delta rules from Trajectory H04 for the valve and comparison case

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare the connected tanks:
   - V1: Compare A vs B
   - V2: Compare B vs C
   - V3: Compare C vs D
3. Determine the comparison case (HIGH, EQUAL, LOW)
4. Retrieve the Trajectory H04-specific delta vector for the valve and comparison case
5. [reuse skill: valve-delta-application | when: valve action | provides: updated tank levels]
   - Pass current levels [A, B, C, D] and retrieved delta vector [ΔA, ΔB, ΔC, ΔD]

## Verification
- Confirm the comparison case matches the valve's connected tanks
- Verify the Trajectory H04-specific delta vector was used
- Ensure negative levels are clamped to zero (handled by shared skill)

## Constraints / Guardrails
- Only one valve can be active at a time
- Delta vectors must match Trajectory H04 rules for untested cases

## Output
Updated water levels [A', B', C', D'] after applying Trajectory H04-specific delta rules and clamping negatives
