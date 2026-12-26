---
name: state-prediction-tk11-h14
description: |
  Skill: Valve Action Effects Based on Comparison Cases (Delegated Delta Application)
---

# Valve Action Effects Based on Comparison Cases

## Purpose
Apply valve-specific delta vectors to water tanks based on comparison cases (HIGH/LOW/EQUAL) for observed scenarios in trajectory H14, delegating delta application and clamping to the shared `valve-comparison-delta-application` skill.

## When to Use
When simulating the effects of opening V1 or V2 in trajectory H14, with known comparison cases between connected tanks.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specified valve action (V1 or V2)
- Predefined delta vectors for observed valve-comparison cases (from H14 data)

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. [reuse skill: valve-comparison-delta-application | when: valve-case combination | provides: delta vector application with clamping]
4. Use output levels from shared skill as final state

## Verification
- Confirm the valve-case combination matches observed H14 scenarios
- Ensure output levels align with documented H14 transitions
- Validate shared skill's clamping behavior for negative values

## Constraints / Guardrails
- Only supports observed cases from H14 (V1-HIGH, V2-EQUAL/LOW/HIGH)
- Unresolved cases (V1-EQUAL/LOW, V3) are not handled
- Assumes predefined delta vectors match H14 trajectory rules
- Clamping logic is fully delegated to shared skill

## Output
Updated water levels [A', B', C', D'] after applying valve-specific deltas with zero clamping
