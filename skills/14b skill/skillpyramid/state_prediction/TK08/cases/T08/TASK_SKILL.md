# Valve Action Prediction for TK08

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict water levels [A, B, C, D] after opening a specified valve (V1, V2, or V3) based on comparison states between connected tanks

## Possible Strategies
1. Use valve-comparison-logic to determine the comparison state (HIGH/LOW/EQUAL) between connected tanks
2. Apply pre-defined change patterns for the valve+comparison state combination
3. Clamp negative values to zero

## Retrieved Lessons
- valve-comparison-logic: Establishes comparison state (LOW) between connected tanks
- state-prediction-tk08-h02: For V2 with LOW comparison, decrease B by 1
- state-prediction-tk08-h15: Implements comparison-based change rules for valve actions

## Execution Checklist
1. Validate valve assignment and comparison context:
   - V2 connects tanks B (LEFT) and C (RIGHT)
   - Given comparison state is LOW (B < C)
2. Apply change pattern for V2 with LOW comparison:
   - Decrease B by 1 (from 7 to 6)
   - Other tanks remain unchanged
3. Clamp values to zero if needed (not required in this case)
4. Final levels: [9, 6, 8, 8]

## Cautions
- Fixed change patterns may vary between valve types and comparison states
- Must strictly follow non-negative clamping rules
- Some valve/comparison combinations (e.g., V2 LOW) may have limited observed examples

Current observations and environment feedback always override this skill.