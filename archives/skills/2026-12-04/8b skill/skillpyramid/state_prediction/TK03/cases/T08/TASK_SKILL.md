# Valve Effect Prediction (TK03-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the resulting water levels in four tanks (A, B, C, D) after opening a specified valve (V1, V2, or V3) based on pre-opening comparisons between connected tanks and deterministic adjustment rules.

## Possible Strategies
1. **Verify the comparison state** between the tanks connected to the specified valve (V1: A-B, V2: B-C, V3: C-D).
2. **Retrieve the deterministic adjustment rules** for the valve based on the comparison (HIGH, EQUAL, LOW).
3. **Apply the adjustments** simultaneously to all four tanks, ensuring no level drops below zero.

## Retrieved Lessons
- **Valve-comparison-adjustment** (deterministic change patterns for valves): 
  - For **V1 (A-B)**, when comparison is **EQUAL (A = B)**: A decreases by 1, B increases by 1.
- **State-prediction-tk03-h01** (comparison-based adjustment logic): 
  - Confirms that EQUAL comparisons for V1 require A↓/B↑ adjustments.
- **State-prediction-tk03-h05** (shared comparison logic): 
  - Validates that adjustments for V1 are applied directly to A and B, with no indirect effects on other tanks.

## Execution Checklist
1. **Verify comparison state**: 
   - For V1, compare A and B. If A = B (EQUAL), proceed with A↓/B↑.
2. **Apply adjustments**: 
   - A: 1 - 1 = 0 (clamp to 0 if negative)
   - B: 1 + 1 = 2
   - C and D remain unchanged (5 and 9).
3. **Output result**: [0, 2, 5, 9].

## Cautions
- Assumes the retrieved adjustment rules are accurate and applicable to the current comparison state.
- No indirect effects on tanks not directly connected to the valve (e.g., V1 only affects A and B).
- Clamp negative levels to zero (e.g., A=0 after adjustment).

Current observations and environment feedback always override this skill.