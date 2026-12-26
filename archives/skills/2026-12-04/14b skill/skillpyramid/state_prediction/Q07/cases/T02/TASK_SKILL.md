# Queue Rearrangement Prediction for Q07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, or K3) by applying case-specific color-based rearrangement rules.

## Possible Strategies
1. Identify the two cards of the inspected color in the current queue
2. Determine their spatial distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT)
3. Apply the key-specific transformation rule for the detected case
4. Calculate the resulting queue state based on observed behavior patterns

## Retrieved Lessons
- **color-positional-rearrangement**: Provides framework for identifying spatial distribution of inspected color cards and applying case-specific rules
- **state-prediction-q07-h03**: Demonstrates key-specific transformation patterns for K2 (R) in BOTH_RIGHT case (shift both R cards left by one position and move the original position 4 card to the end)

## Execution Checklist
1. Confirm the inspection color for the pressed key (K2 → R)
2. Locate both R cards in the current queue: R61 (position 4) and R34 (position 6)
3. Verify the position case is BOTH_RIGHT (both R cards in positions 4-6)
4. Apply the rearrangement rule for K2 (R) in BOTH_RIGHT case:
   - Shift both R cards left by one position (R61 → position 3, R34 → position 5)
   - Move the original position 4 card (R61) to the end of the queue (position 6)
5. Update the queue with the new positions of all cards

## Cautions
- Rules are specific to the observed behavior in trajectory H03 and may not apply to untested configurations
- Assumes exactly two cards of the inspected color exist in the queue
- Does not handle edge cases where the color cards are not in a valid case (e.g., one card missing)

Current observations and environment feedback always override this skill.