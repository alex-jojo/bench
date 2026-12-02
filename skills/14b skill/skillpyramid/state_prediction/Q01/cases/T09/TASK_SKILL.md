# Queue State Prediction for K3 Press (Green, BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 when both green cards are in positions 4-6 (BOTH_RIGHT case).

## Possible Strategies
Apply the K3-specific rearrangement rule for green cards in the BOTH_RIGHT configuration. Based on observed patterns, this involves swapping the positions of the two green cards within the right half.

## Retrieved Lessons
- **color-based-card-rearrangement**: Establishes that key presses trigger deterministic rearrangements based on color-specific spatial configurations.
- **state-prediction-q01-h08**: Confirms that pressing K3 when both green cards are in the right half (BOTH_RIGHT) swaps their positions.
- **state-prediction-q01-h13**: Provides context for K3's behavior with green cards in different configurations.

## Execution Checklist
1. Identify the two green cards in the current queue (G12 and G58).
2. Validate they are in positions 4-6 (BOTH_RIGHT case).
3. Apply the K3-specific rule: swap the positions of the two green cards within the right half.
4. Update the queue with the new positions of green cards while keeping other cards unchanged.

## Cautions
- This rule assumes the observed behavior from h08 applies universally to the BOTH_RIGHT case for K3.
- No explicit rule exists for K3's BOTH_RIGHT behavior in the provided context, so this prediction relies on inferred patterns.
- If the environment's actual rule differs, the prediction may fail.

Current observations and environment feedback always override this skill.