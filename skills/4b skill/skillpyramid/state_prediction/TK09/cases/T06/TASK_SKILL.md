# Valve Effect Prediction for Tank 09-H06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V2 based on the comparison between tanks B and C.

## Possible Strategies
1. Identify the valve's assigned tanks (B and C for V2)
2. Evaluate the comparison state (B vs C) to determine the effect
3. Apply the valve's effect to the relevant tanks
4. Clamp all tank values to zero if they go below zero

## Retrieved Lessons
- When B < C (LOW), D increases by 1 (from skill: valve-effects-based-on-tank-comparisons)
- V2 only affects tanks B and C, but some trajectory data shows D is also affected (from skill: state-prediction-tk09-h08)
- The problem states that only the specified valve opens, so other valves are inactive (from task context)

## Execution Checklist
- Current tank levels: [5, 2, 4, 5]
- Valve: V2 (B and C)
- Comparison: B (2) < C (4) → LOW
- Apply V2 effect: D increases by 1
- Final levels: [5, 2, 4, 6]

## Cautions
- This solution assumes the comparison state is accurately interpreted
- The effect on D when B < C is inconsistent with some trajectory data (from skill: state-prediction-tk09-h19)
- The problem states that only the specified valve opens, so other valves are inactive
- If the environment provides different rules, they should override this skill