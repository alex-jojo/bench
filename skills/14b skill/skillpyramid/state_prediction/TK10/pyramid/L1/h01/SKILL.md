---
name: state-prediction-tk10-h01
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Delegates to Shared Adjustment)
---

# Valve Action Effects Based on Tank Comparisons

## Purpose
Predict the resulting water levels after a valve action by delegating tank comparison and level adjustment to the shared `tank-comparison-level-adjustment` skill.

## When to Use
When executing a valve action (V1, V2, or V3) and needing to determine the resulting tank levels based on predefined rules for the valve's assigned tank pair.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. Identify the valve being opened (V1, V2, or V3).
2. [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: updated tank levels]
3. Return the updated tank levels from the shared adjustment mechanism.

## Verification
- Confirm the shared skill correctly identifies the valve's assigned tank pair and comparison state.
- Ensure the shared skill applies the correct level adjustments as defined for the valve and comparison state.
- Verify that negative tank levels are clamped to 0 as required.

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Changes are applied to all tanks simultaneously
- Negative tank levels are clamped to 0

## Output
The updated water levels of all four tanks [A, B, C, D] after applying the valve-specific adjustments based on the comparison state
