# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Evaluate the comparison state between connected tanks using the `valve-comparison-state-evaluator` skill, then apply pre-defined change patterns for the valve and state combination. Clamp results to non-negative values.

## Retrieved Lessons
- **state-prediction-tk07-h05**: Valve-specific change patterns for V2 HIGH state involve decreasing C by 1.
- **valve-comparison-state-evaluator**: Confirms B (4) > C (1) establishes HIGH state for V2.
- **state-prediction-tk07-h08**: Confirms V2 HIGH → decrease C by 1.
- **state-prediction-tk07-h07**: Confirms V2 HIGH → decrease C by 1.

## Execution Checklist
1. **Evaluate Comparison State**  
   Use `valve-comparison-state-evaluator` for V2 (B-C).  
   - B = 4, C = 1 → HIGH (B > C).

2. **Apply Valve-Specific Rule for V2 HIGH**  
   - Decrease C by 1 → C = 1 - 1 = 0.

3. **Clamp Negative Values**  
   - C = 0 (no negative values in this case).

4. **Return Updated Levels**  
   - A: 6 (unchanged), B: 4 (unchanged), C: 0, D: 5 (unchanged).

## Cautions
- Only applies to tested valve-state combinations (V2 HIGH in this case).
- Does not handle untested scenarios (e.g., V2 EQUAL or LOW).
- Ensure no other valves are active simultaneously.

Current observations and environment feedback always override this skill.