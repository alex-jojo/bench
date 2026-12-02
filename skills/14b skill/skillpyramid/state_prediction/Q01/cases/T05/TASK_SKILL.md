# Color-Key Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, K3) based on the color-specific spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the target color's cards.

## Possible Strategies
1. Identify the color inspected by the key (K1 → R, K2 → B, K3 → G)
2. Locate both cards of the target color in the current queue
3. Determine the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific rearrangement rule for the identified configuration
5. Compute the resulting queue state

## Retrieved Lessons
- **color-based-card-rearrangement**: Key presses trigger deterministic rearrangements based on color-specific spatial configurations. Same key and configuration always use the same rule.
- **state-prediction-q01-h13**: For K1 (R) with SPLIT configuration, the right red card moves to position 1 and the left red card moves to position 2.
- **state-prediction-q01-h17**: For K1 (R) with SPLIT configuration, the first two positions of the queue are swapped.

## Execution Checklist
1. Identify the target color (R for K1)
2. Locate both red cards in the current queue: R87 (position 1) and R33 (position 6)
3. Confirm SPLIT configuration (one red in positions 1-3, one in 4-6)
4. Apply the K1-SPLIT rule from state-prediction-q01-h13: 
   - Move R33 (position 6) to position 1
   - Move R87 (position 1) to position 2
5. Update the queue with these changes:
   - New position 1: R33
   - New position 2: R87
   - Remaining cards: G59, B80, B85, G1

## Cautions
- Multiple rules exist for K1-SPLIT (h13 vs h17), but h13 is more specific to position movement
- Always verify against observed patterns in the current instance
- Avoid assuming rules not explicitly supported by the data
- Same key-case combination must consistently apply the same rule

Current observations and environment feedback always override this skill.