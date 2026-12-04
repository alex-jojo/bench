# Valve Action Prediction for V1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for valve V1 actions based on tank comparison (HIGH/EQUAL/LOW) and predefined adjustment rules.

## Possible Strategies
1. Evaluate A vs B comparison state
2. Apply V1-specific adjustment pattern from trajectory H04 for LOW comparison
3. Clamp negative values to zero

## Retrieved Lessons
- tank-comparison-level-adjustment provides core comparison logic and clamping rules
- state-prediction-tk10-h04 defines V1 adjustment pattern: [A:0, B:-1, C:0, D:+1] for LOW comparison
- state-prediction-tk10-h17 validates proper handling of tank level changes with comparison-based adjustments

## Execution Checklist
1. Confirm valve is V1 and comparison is LOW (A < B)
2. Apply adjustment: 
   - A remains unchanged (0)
   - B decreases by 1
   - C remains unchanged (0)
   - D increases by 1
3. Clamp any negative values to 0
4. Verify final levels: [A, B-1, C, D+1]

## Cautions
- Only applies to V1 with LOW comparison (A < B)
- Must use exact adjustment pattern from trajectory H04
- Always clamp negative values to 0
- Comparison must be evaluated left-to-right (A vs B)

Current observations and environment feedback always override this skill.