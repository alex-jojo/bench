---
name: state-prediction-tk05-h12
description: |
  Applies specific valve effects (V1, V2, V3) based on tank comparisons using the shared tank-comparison-adjustment logic. Handles observed cases and notes unresolved scenarios.
---

# Skill: Tank Valve Effect - H12

## Purpose
Applies specific valve effects (V1, V2, V3) based on tank comparisons using the shared tank-comparison-adjustment logic. Handles observed cases and notes unresolved scenarios.

## When to Use
- When analyzing trajectory H12's valve effects.
- When the comparison between connected tanks is determined and valve-specific rules apply.

## Inputs / Expected Context
- Current levels of tanks A, B, C, D.
- Valve action (V1, V2, or V3) to be opened.
- Comparison result (HIGH, EQUAL, LOW) between connected tanks.

## Workflow
1. **Determine Valve and Connection**: Identify the valve (V1, V2, or V3) and its connected tanks (A-B, B-C, or C-D).
2. **Check Comparison**: Compare the left tank's level to the right tank's level (e.g., A vs. B for V1).
3. **[reuse skill: tank-comparison-adjustment | when: comparison result | provides: level adjustments]**
4. **Simultaneous Changes**: Update all affected tanks' levels at once.
5. **Clamp to Zero**: Set any negative levels to zero.

## Verification
- Confirm that only the specified valve's rules are applied.
- Ensure adjustments match the comparison result and valve-specific logic.
- Validate that all changes occur simultaneously and levels are clamped to zero.

## Constraints / Guardrails
- Only the specified valve's adjustment rules are applied.
- Other valves remain inactive.
- Unresolved comparison cases (e.g., V1's HIGH) are not inferred.

## Output
- Updated levels of all tanks after the valve operation, with levels clamped to zero if necessary.
