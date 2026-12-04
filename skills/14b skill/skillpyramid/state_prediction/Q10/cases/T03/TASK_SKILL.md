# Key-Press State Prediction for Card Queue Manipulation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for card queue manipulation based on key presses, color configurations, and position cases.

## Possible Strategies
Apply key-specific rearrangement rules based on the inspection color and position case (BOTH_LEFT, BOTH_RIGHT, SPLIT). For K2 (B) with BOTH_RIGHT case, shift blue cards left by one position and move the card before the first blue card to the end.

## Retrieved Lessons
- **key-color-configuration-rearrangement**: Provides high-level pattern for key press actions based on color card configurations.
- **state-prediction-q10-h05**: Contains provisional logic for K2 presses with B color and BOTH_RIGHT case, indicating that blue cards shift left by one position and the card before the first blue card moves to the end.
- **state-prediction-q10-h04**: Contains provisional logic for K2 presses with B color and position case parameters, including observed behavior for split and both-right configurations.

## Execution Checklist
1. **Identify Target Color Cards**: For K2 (B), locate both blue cards in the current queue. In the current state, blue cards are at positions 4 (B1) and 5 (B57).
2. **Determine Position Case**: Both blue cards are in positions 4 and 5, which falls under the BOTH_RIGHT case (positions 4–6).
3. **Apply Key-Specific Rule**: For K2 with BOTH_RIGHT case:
   - Shift blue cards left by one position (B1 → position 3, B57 → position 4).
   - Move the card before the first blue card (position 3: G16) to the end (position 6).
4. **Compute New Queue**: Update the queue accordingly.

## Cautions
- Rules are provisional and may vary across trajectories. Ensure consistency within the same trajectory.
- The observed rule for K2 with BOTH_RIGHT case assumes the card before the first blue card moves to the end. Verify this behavior if new data emerges.
- Avoid applying this rule to untested configurations (e.g., SPLIT cases for K2) without further evidence.

Current observations and environment feedback always override this skill.