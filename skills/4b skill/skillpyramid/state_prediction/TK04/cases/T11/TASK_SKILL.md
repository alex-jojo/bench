# Valve Effect Prediction for V3 with EQUAL Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening valve V3 when the comparison between tanks C and D is EQUAL.

## Possible Strategies
1. **Confirm Comparison**: Verify that tanks C and D are equal (C = D) as per the input.
2. **Apply V3's Effect**: Use the predefined effect for V3 when C and D are EQUAL: D increases by 1, C remains unchanged.
3. **Simultaneous Updates**: Adjust all affected tanks at once, ensuring no negative values.

## Retrieved Lessons
- **Valve Effect Logic**: When C and D are EQUAL, D increases by 1 (from the retrieved skill's V3 workflow).
- **Simultaneous Changes**: All tank modifications occur together, not sequentially.
- **Clamping to Zero**: If any tank level drops below zero, it is set to zero (though irrelevant here).

## Execution Checklist
- **Check Comparison**: Confirm C and D are equal (C=4, D=4 in this case).
- **Apply D Increase**: Add 1 to D (D becomes 5).
- **Leave C Unchanged**: C remains at 4.
- **Validate Levels**: Ensure all tanks are non-negative (A=9, B=5, C=4, D=5).

## Cautions
- Assumes the comparison is explicitly EQUAL as specified.
- Ignores other valve effects (e.g., V1 or V2) since only V3 is active.
- No commands are generated due to an empty action space; the skill relies on logical computation.
- If the comparison were not EQUAL, this skill would fail, requiring a different approach.

Current observations and environment feedback always override this skill.