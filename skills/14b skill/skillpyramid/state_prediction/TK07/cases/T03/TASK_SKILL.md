# Valve Action Level Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels in tanks A-D after opening valve V1, V2, or V3 based on comparison states (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
1. Use valve-comparison-state-evaluator to determine the comparison state between assigned tanks
2. Apply valve-specific change rules based on the comparison state
3. Clamp any negative tank levels to zero

## Retrieved Lessons
- valve-comparison-state-evaluator: Provides comparison state evaluation for valve actions
- state-prediction-tk07-h05: Defines tank level change rules for specific valve-comparison combinations
- state-prediction-tk07-h20: Confirms V1 HIGH rule (decrease B by 1, increase C by 1)

## Execution Checklist
1. Evaluate comparison state between assigned tanks for V1 (A-B)
   - For V1: Compare A (7) and B (5) → HIGH (A > B)
2. Apply V1 HIGH rule:
   - Decrease B by 1 → 5 - 1 = 4
   - Increase C by 1 → 10 + 1 = 11
   - A and D remain unchanged
3. Clamp negative values to zero (not needed here)
4. Return final levels: [7, 4, 11, 3]

## Cautions
- Rules may vary between instances; ensure correct rule application for the specific valve and comparison state
- Only the specified valve is activated; other valves remain inactive
- Negative levels must be clamped to zero

Current observations and environment feedback always override this skill.