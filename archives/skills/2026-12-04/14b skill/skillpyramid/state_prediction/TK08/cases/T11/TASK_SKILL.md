# Valve Effect Prediction for V1-HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening V1 when A (LEFT) > B (RIGHT)

## Possible Strategies
1. Confirm comparison state is HIGH between A and B using valve-comparison-logic
2. Apply V1-specific rule for HIGH state: B increases by 1
3. Clamp all levels to ≥0

## Retrieved Lessons
- valve-comparison-logic: Confirms HIGH state requires A > B
- state-prediction-tk08-h15: V1-HIGH case increases B by 1
- state-prediction-tk08-h08: Confirms V1-HIGH pattern matches B+1
- state-prediction-tk08-h11: Validates B+1 for V1-HIGH

## Execution Checklist
1. Verify A > B using comparison logic
2. Apply delta: [A, B+1, C, D]
3. Ensure no tank level falls below 0
4. Return [A', B', C', D'] as final state

## Cautions
- Only applies to V1 valve
- Only when comparison state is HIGH (A > B)
- Does not modify tanks C and D
- Must apply all changes simultaneously

Current observations and environment feedback always override this skill.