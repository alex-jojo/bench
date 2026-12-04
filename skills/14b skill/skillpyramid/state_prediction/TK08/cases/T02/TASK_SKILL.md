# Valve Action Prediction for V1 HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening V1 when tanks A (LEFT) and B (RIGHT) show HIGH comparison (A > B)

## Possible Strategies
1. Confirm V1 connects tanks A and B
2. Apply rule: When V1 opens and A > B, B increases by 1
3. Clamp all levels to ≥ 0

## Retrieved Lessons
- valve-comparison-logic: Confirms HIGH state means A > B
- state-prediction-tk08-h15: Defines V1 HIGH rule as B +1
- state-prediction-tk08-h18: Validates V1 HIGH applies only to B

## Execution Checklist
1. Verify valve assignment: V1 connects A (LEFT) and B (RIGHT)
2. Confirm comparison state is HIGH (A > B)
3. Apply change: B = B + 1
4. Ensure no tank levels fall below 0
5. Leave C and D unchanged

## Cautions
- Only B tank changes for V1 HIGH scenario
- Changes apply simultaneously to all tanks
- Negative levels are clamped to 0
- Do not modify tanks C and D
- Use only the observed V1 HIGH rule from tested scenarios

Current observations and environment feedback always override this skill.