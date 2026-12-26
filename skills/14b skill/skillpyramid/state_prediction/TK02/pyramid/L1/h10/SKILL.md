---
name: state-prediction-tk02-h10
description: |
  Predict tank level changes using tested valve delta rules with shared application logic
---

# Valve Action Effects Based on Tank Comparisons (H10)

## Purpose
Predict resulting tank levels after opening a valve, using predefined delta vectors for observed comparison states in trajectory H10 with a shared application mechanism.

## When to Use
When applying valve actions (V1, V2, or V3) to the specific tank configurations observed in trajectory H10.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- [reuse skill: valve-delta-application | when: applying tested delta rules | provides: core delta application logic]

## Workflow
1. Identify the specified valve (V1, V2, or V3)
2. Compare connected tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Determine comparison case (HIGH, EQUAL, LOW) based on tank levels
4. Retrieve tested delta vector for this valve and case:
   - V1 (A-B): EQUAL → [+1, 0, 0, -1]
   - V2 (B-C): HIGH → [-1, 0, 0, 0]
   - V3 (C-D): LOW → [-1, 0, -1, 0]
5. [reuse skill: valve-delta-application | when: applying tested delta rules | provides: core delta application logic]
   - Pass the delta vector and current levels to the shared skill
6. Clamp any negative values to zero as required

## Verification
- Confirm comparison case matches observed trajectory H10 conditions
- Validate delta vector matches predefined rules for tested cases
- Ensure negative levels are clamped to zero via shared skill execution

## Constraints / Guardrails
- Only applies to tested comparison cases from trajectory H10
- Unresolved cases (e.g., V1 with A > B) require additional validation
- Delta vectors must be explicitly defined for each valve and case
- Shared skill must be used for all level updates and clamping

## Output
Updated water levels [A', B', C', D'] after applying tested delta rules and clamping negatives through shared application logic
