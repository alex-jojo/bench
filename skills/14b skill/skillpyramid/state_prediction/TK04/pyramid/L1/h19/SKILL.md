---
name: state-prediction-tk04-h19
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

# Valve Action Effects Based on Tank Comparisons (H19)

## Purpose
Apply valve-specific water level changes based on observed comparison states between connected tanks, using a shared comparison mechanism.

## When to Use
When executing valve actions (V1, V2, or V3) and needing to modify tank levels based on comparison states observed in trajectory H19.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action required | provides: tank comparison state]
2. Apply H19-specific change rules based on the comparison state:
   - For V1: If comparison state is LOW (A < B), increase B by 1
   - For V2: If comparison state is LOW (B < C), increase D by 1
   - For V3: If comparison state is EQUAL (C = D), increase D by 1
3. Clamp all tank levels to nonnegative values after applying changes

## Verification
Confirm that the shared skill's comparison state matches H19's observed effects:
- V1: B +1 when A < B
- V2: D +1 when B < C
- V3: D +1 when C = D

## Constraints / Guardrails
- Only applies observed patterns from H19 (untested cases default to no change)
- Does not assume behavior for unobserved comparison states
- Relies on shared skill for comparison logic

## Output
Modified water levels [A', B', C', D'] after applying H19-specific valve effects based on tank comparisons
