# Valve V1 Low Comparison Impact Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening valve V1 with a LOW comparison between tanks A and B, applying the specified four-tank delta and clamping negative values.

## Possible Strategies
1. **Identify comparison**: Confirm the comparison between tanks A and B (LOW indicates A < B).
2. **Apply valve effect**: Execute the corresponding tank level changes based on the comparison result (B → +1, C → -1).
3. **Clamp values**: Ensure all tank levels remain nonnegative after applying changes.

## Retrieved Lessons
- **valve-impact-rules**: Defines the effect of V1 LOW as B +1 and C -1.
- **valve-impact-rules-framework**: Ensures simultaneous application of changes and clamping to zero if necessary.

## Execution Checklist
1. **Verify comparison**: Confirm tanks A and B are compared (LOW indicates A < B).
2. **Apply delta**: 
   - Tank B: Add 1.
   - Tank C: Subtract 1.
3. **Clamp values**: 
   - If any tank level becomes negative, set it to 0.
4. **Output result**: Return the modified tank levels [A', B', C', D'].

## Cautions
- Ensure the comparison is strictly between tanks A and B for V1.
- Avoid mixing effects from other valves (V2/V3) as they remain inactive.
- Validate that the delta application does not inadvertently affect tanks outside the valve's assigned range (A/B).
- If the comparison result is not LOW, this skill is not applicable.

Current observations and environment feedback always override this skill.