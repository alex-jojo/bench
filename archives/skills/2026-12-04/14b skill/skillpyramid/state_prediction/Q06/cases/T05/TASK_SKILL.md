# Predict Queue After Key Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing a key (K1, K2, or K3) based on color distribution and position case rules for card rearrangement.

## Possible Strategies
1. Identify the inspected color based on the key pressed (K1 → G, K2 → B, K3 → R)
2. Locate both cards of the inspected color in the queue
3. Determine the position case (BOTH_LEFT, SPLIT, BOTH_RIGHT)
4. Apply the key-specific transformation rule for the identified case
5. Compute the resulting queue state based on observed patterns

## Retrieved Lessons
- From `state-prediction-q06-h15`: K1 (Green) - BOTH_LEFT case involves moving the rightmost green card to position 6
- From `state-prediction-q06-h04`: K1 (Green) - BOTH_LEFT case involves moving the second green card to the end of the queue
- From `color-distribution-based-rearrangement`: Transformations are position-specific and vary per key and distribution type

## Execution Checklist
1. Confirm the inspected color for K1 is Green (G)
2. Verify both green cards are in positions 2 (G33) and 3 (G19) → BOTH_LEFT case
3. Apply the K1/BOTH_LEFT rule: Move the rightmost green card (G19 at position 3) to position 6
4. Construct the new queue: [B75, G33, R54, B14, R23, G19]

## Cautions
- Only apply rules for tested cases (K1/BOTH_LEFT is supported by trajectory evidence)
- Do not assume rules for untested cases (e.g., K1/SPLIT or K1/BOTH_RIGHT)
- Ensure single-action accuracy to avoid budget exhaustion

Current observations and environment feedback always override this skill.