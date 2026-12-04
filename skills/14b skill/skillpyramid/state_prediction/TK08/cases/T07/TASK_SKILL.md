# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels [A, B, C, D] after opening a specific valve (V1, V2, or V3) based on comparison state (HIGH/LOW/EQUAL) of connected tanks

## Possible Strategies
1. Use valve-comparison-logic to determine the comparison state of connected tanks
2. Apply valve-specific change patterns based on the comparison state
3. Clamp negative values to zero after applying changes

## Retrieved Lessons
- valve-comparison-logic: Determines comparison state (HIGH/LOW/EQUAL) for connected tanks before valve action
- state-prediction-tk08-h02: For V2 EQUAL case, decreases A and B by 1 (e.g., [4,6,6,2] → [3,5,6,2])
- state-prediction-tk08-h13: For V2 EQUAL, applies change pattern [-1, -1, 0, 0]

## Execution Checklist
1. Confirm valve V2 connects tanks B (LEFT) and C (RIGHT)
2. Verify current levels [A=6, B=4, C=4, D=6] show B and C are EQUAL
3. Apply V2 EQUAL rule: Decrease A by 1 and B by 1, leave C and D unchanged
4. Calculate new levels: A=6-1=5, B=4-1=3, C=4, D=6
5. Clamp any negative values to zero (none needed here)

## Cautions
- Only applies to V2 EQUAL case as observed in trajectory H02 and H13
- Untested scenarios (V2 HIGH/LOW) may have different rules
- Always verify comparison state before applying changes
- Ensure all level adjustments are applied simultaneously

Current observations and environment feedback always override this skill.