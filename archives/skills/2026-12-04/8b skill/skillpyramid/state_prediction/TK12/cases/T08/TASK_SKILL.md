# Valve Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank levels after opening a specified valve (V1, V2, or V3) based on comparative adjustments between connected tanks.

## Possible Strategies
1. Identify the connected tank pair for the specified valve (V1: A-B)
2. Compare the left and right tanks using the given comparison result (HIGH, EQUAL, LOW)
3. Apply the adjustment logic to the left tank:
   - HIGH: Decrease left tank by 1
   - EQUAL: No change
   - LOW: Increase left tank by 1
4. Leave the right tank unchanged
5. Clamp all tank levels to ≥0

## Retrieved Lessons
- The left tank (A) of V1's pair (A-B) will decrease by 1 when comparison is HIGH
- The right tank (B) remains unchanged
- Tanks C and D are unaffected by V1 operation
- All adjustments occur simultaneously

## Execution Checklist
- Verify the valve is V1 (connected to A-B)
- Confirm comparison is HIGH (A > B)
- Subtract 1 from tank A
- Leave tank B unchanged
- Maintain tanks C and D at their original levels
- Ensure all values are ≥0

## Cautions
- This prediction assumes the fixed adjustment rules from the observed trajectory
- Only applies to the specified valve (V1) and its connected pair (A-B)
- Does not account for potential variations in other scenarios
- No cascading effects beyond the connected pair

Current observations and environment feedback always override this skill.