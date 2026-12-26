# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a button press by evaluating the pre-press relationship of the inspection pair and applying the corresponding edit rule.

## Possible Strategies
1. **Classify the inspection pair's pre-press relationship** (direct, indirect, disconnected) by checking connectivity.
2. **Apply button-specific edit rules** based on the relationship:
   - For **K2 (CD)**:
     - *Disconnected*: Add CD.
     - *Indirect*: Remove BD.
     - *Direct*: No change.
3. **Update the track map** by applying the identified edit.

## Retrieved Lessons
- **button-action-relationship-based-abstract-pattern**: Provides a schema for determining edits based on inspection pair relationships.
- **state-prediction-r04-h12**: Confirms that for K2 (CD) with an indirect relationship, BD is removed.
- **state-prediction-r04-h13**: Validates that K2 (CD) removes BD when C and D are indirectly connected.

## Execution Checklist
1. **Check current tracks**: Verify the presence of tracks AB, AC, AD, AE, BC, BD, CE, DE.
2. **Classify CD relationship**:
   - C is connected to B (BC) and D via B (BD).
   - D is connected to E (DE) and C via E (CE).
   - No direct CD track exists, but C and D are connected through B and E → **Indirect**.
3. **Apply K2 rule for indirect CD**: Remove BD.
4. **Update track list**: Remove BD from the current tracks.

## Cautions
- Ensure the pre-press relationship is correctly classified (e.g., indirect vs. disconnected).
- Rules for K2 are deterministic for indirect relationships but may vary if new evidence emerges.
- No rule applies if the inspection pair is not defined for the button.

Current observations and environment feedback always override this skill.