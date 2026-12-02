# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a valve based on the comparison between its assigned tanks.

## Possible Strategies
1. Evaluate the comparison between the valve's assigned tanks (B and C for V2).
2. Apply the valve's fixed effect based on the comparison result (HIGH, EQUAL, or LOW).
3. Calculate new tank levels with simultaneous changes and zeroing constraints.

## Retrieved Lessons
- Valve effects are determined by tank comparison outcomes (valve-effects-comparison-pattern).
- For V2 (B & C) with HIGH comparison, the effect is to decrease C by 1 (state-prediction-tk11-h06).
- V2's effect is consistent with the problem's constraints when applied to the given comparison (B > C).

## Execution Checklist
- Evaluate the comparison between B and C: B=8, C=5 → HIGH.
- Apply V2's effect for HIGH: Decrease C by 1.
- Calculate new levels: A=4, B=8, C=5-1=4, D=4.
- Clamp any resulting tank level below zero to zero (no changes needed here).

## Cautions
- Ensure comparison evaluation is done before effect application.
- Verify simultaneous change calculations.
- Apply zeroing rules to all tanks.
- Use the provided comparison result and valve assignment strictly.
- Current observations and environment feedback always override this skill.