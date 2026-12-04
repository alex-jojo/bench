---
name: state-prediction-tk04-h20
description: |
  Skill: Valve Action Effects Based on Tank Comparisons
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Apply observed valve-specific level changes based on tank comparisons using a reusable comparison framework.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to modify tank levels based on predefined comparison rules.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
[reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison-based level changes]
1. Use the shared skill to determine the comparison state (HIGH/LOW/EQUAL) for the valve's connected tanks.
2. Apply valve-specific level changes based on the returned comparison state:
   - For V2 (B-C) HIGH → B-1, C+1
   - For V2 (B-C) LOW → B+1, C-1
   - For V3 (C-D) HIGH → D+1
   - For V1 (A-B) LOW → B+1
3. Clamp any resulting negative levels to zero.

## Verification
Confirm that the shared skill's comparison state correctly triggers the predefined level changes:
- V2 (B-C) HIGH → B-1, C+1
- V2 (B-C) LOW → B+1, C-1
- V3 (C-D) HIGH → D+1
- V1 (A-B) LOW → B+1

## Constraints / Guardrails
- Unresolved cases: V2 (B-C) LOW shows D+1 in trajectory (likely data error)
- No rules for V1 (A-B) HIGH/EQUAL or V3 (C-D) LOW/EQUAL
- V2 (B-C) changes should only affect B and C

## Output
Modified water levels [A', B', C', D'] after applying valve-specific changes based on tank comparisons
