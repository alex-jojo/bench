# Queue Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) by applying the color-specific rearrangement rule determined by the spatial distribution of the inspected color's cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).

## Possible Strategies
1. Identify the two cards of the inspected color in the queue.
2. Determine their spatial distribution (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
3. Apply the case-specific rearrangement rule for the pressed key and detected case.
4. Compute the new queue state based on the applied rule.

## Retrieved Lessons
- **color-positional-rearrangement**: Provides the framework for identifying spatial distributions and applying case-specific transformations.
- **state-prediction-q07-h03**: Specifies that for K3 (G) in the BOTH_LEFT case, the two G cards are swapped and the second is moved to the end of the queue.

## Execution Checklist
1. Confirm the inspected color for the pressed key (K3 → G).
2. Identify the positions of the two G cards in the current queue: G30 (position 1) and G5 (position 3).
3. Verify the spatial distribution is BOTH_LEFT (both cards in positions 1–3).
4. Apply the rule from state-prediction-q07-h03:
   - Swap the two G cards (G30 and G5).
   - Move the second G card (originally in position 3) to the end of the queue.
5. Update the queue state accordingly.

## Cautions
- Rearrangement rules are instance-specific and must be applied based on observed behavior in the current task.
- Ensure the spatial distribution is strictly determined from the current queue state before applying any transformation.
- Do not assume rules for unobserved cases (e.g., K3 with BOTH_RIGHT or SPLIT).

Current observations and environment feedback always override this skill.