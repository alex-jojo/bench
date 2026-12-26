# Queue Rearrangement for K2 (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when both blue cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
Apply the K2-BOTH_LEFT rearrangement rule derived from Q06 trajectories, which moves the left blue card to position 2 and the right blue card to position 4, with the card originally in position 4 moving to position 1.

## Retrieved Lessons
- **key-color-branch-rearrangement-rules**: Establishes the framework for conditional permutations based on key, color, and branch state.
- **state-prediction-q06-h13**: Confirms the specific K2-BOTH_LEFT rule where the left blue card moves to position 2 and the right blue card moves to position 4.
- **state-prediction-q06-h10**: Validates the pattern of moving the card from position 4 to position 1 when B cards are in BOTH_LEFT.

## Execution Checklist
1. Verify the current queue has two blue cards in positions 1-3 (BOTH_LEFT case).
2. Identify the card in position 4 (original position 4).
3. Move the card from position 4 to position 1.
4. Move the left blue card (position 1) to position 2.
5. Move the right blue card (position 3) to position 4.
6. Maintain the relative order of other cards not involved in the rearrangement.

## Cautions
- This rule applies only when the B cards are in the left half (BOTH_LEFT).
- The rule assumes the card in position 4 is moved to position 1, which is consistent with observed Q06 trajectories.
- If the current queue does not match the observed patterns, the rule may not apply, and alternative strategies should be considered.

Current observations and environment feedback always override this skill.