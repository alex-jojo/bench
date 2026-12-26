# Valve Action State Predictor for V2-High

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening valve V2 when the comparison between tanks B and C is HIGH (B > C).

## Possible Strategies
Evaluate the HIGH comparison state between B and C using the valve-comparison-state-evaluator, then apply V2's predefined level adjustments for this scenario, ensuring non-negative results.

## Retrieved Lessons
- valve-comparison-state-evaluator: Provides comparison state validation between assigned tanks for V2 (B-C)
- state-prediction-tk07-h05: Defines V2's level adjustment rules for HIGH comparisons (decrease C by 1)
- state-prediction-tk07-h20: Demonstrates simultaneous application of changes and clamping to zero

## Execution Checklist
1. Validate input matches V2's assignment (B and C tanks)
2. Confirm comparison state is HIGH (B > C) using valve-comparison-state-evaluator
3. Apply V2's HIGH-specific level adjustments:
   - Decrease C by 1
   - Leave A, B, and D unchanged
4. Clamp any resulting negative values to zero
5. Return updated levels [A, B, C, D]

## Cautions
- Requires precise knowledge of V2's HIGH adjustment pattern
- Assumes no external interference beyond the specified valve action
- Depends on accurate initial level validation and comparison state evaluation

Current observations and environment feedback always override this skill.