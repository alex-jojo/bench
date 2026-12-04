# Color-Based Queue Prediction for K3 (G) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color G) when both G cards are located in the left half (positions 1–3).

## Possible Strategies
1. Identify the target color (G) for K3.
2. Locate both G cards in the current queue.
3. Confirm their positions fall in BOTH_LEFT (positions 1–3).
4. Apply the inferred rearrangement rule for K3+BOTH_LEFT.
5. Calculate the new queue configuration.

## Retrieved Lessons
- From **state-prediction-q05-h10**: When both G cards are in the left half (BOTH_LEFT), pressing K3 moves the rightmost G card in the left half to the end of the queue (position 6). Example: G95 at position 3 → position 6.
- From **state-prediction-q05-h06**: K3+BOTH_LEFT rules are less explicitly defined than K3+BOTH_RIGHT, but patterns from other keys suggest deterministic movement of the inspected color's cards.

## Execution Checklist
1. **Verify the target color**: Confirm K3 corresponds to color G (from inspection_colors).
2. **Locate G cards**: Identify the positions of both G cards in the current queue.
3. **Check distribution**: Ensure both G cards are in positions 1–3 (BOTH_LEFT).
4. **Apply rule**: Move the rightmost G card in the left half to position 6.
5. **Predict queue**: Update the queue with the new position of the moved G card.

## Cautions
- The exact rule for K3+BOTH_LEFT is inferred from limited observations (e.g., H10). If the environment deviates from this pattern, the prediction may fail.
- No explicit action commands are available in the action_space; this skill only predicts the outcome of pressing K3.
- The same key/case combination must consistently apply the same rule across all instances.

Current observations and environment feedback always override this skill.