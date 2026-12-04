---
name: state-prediction-tk09-h18
description: |
  Skill: Valve Action Effects from Trajectory H18 with shared comparison logic
---

# Valve Action Effects from Trajectory H18

## Purpose
Apply trajectory-specific tank level changes based on valve comparisons using a reusable comparison mechanism.

## When to Use
When executing valve actions from Trajectory H18 where specific tank level changes depend on comparison states (LOW, EQUAL, HIGH).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH) from Trajectory H18

## Workflow
1. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: updated water levels [A, B, C, D]]
2. Identify the valve's assigned tanks and retrieve the predefined effect rules for Trajectory H18
3. Pass the current water levels, selected valve, and effect rules to the reuse skill
4. Clamp any negative tank levels to 0
5. Return the updated water levels [A, B, C, D] from the reuse skill

## Verification
- Confirm the reuse skill correctly identified the comparison state
- Validate the trajectory-specific effect rule was applied for the valve and comparison state
- Ensure all four tanks received the correct delta changes
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules are specific to Trajectory H18 and may not apply to other scenarios

## Output
Updated water levels [A, B, C, D] after applying Trajectory H18's valve-specific effect rules based on comparison states
