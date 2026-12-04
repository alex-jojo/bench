# Queue Rearrangement Prediction for K3 (G) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue configuration after pressing K3 (which inspects color G) when both G cards are in the right half (positions 4-6) of the queue.

## Possible Strategies
1. Confirm K3 inspects color G (as per inspection_colors map)
2. Locate both G cards in the current queue (G10 and G11 at positions 5 and 6)
3. Apply the known rearrangement rule for K3 when G cards are in BOTH_RIGHT positions
4. Predict the resulting queue state based on the observed pattern

## Retrieved Lessons
- From `state-prediction-q05-h06`: When both G cards are in positions 4-6 (BOTH_RIGHT), pressing K3 swaps positions 1 and 4.
- From `color-based-conditional-card-rearrangement`: The action depends on the inspected color (G for K3) and its spatial distribution (BOTH_RIGHT in this case).

## Execution Checklist
1. Verify the current queue has G cards in positions 4-6 (BOTH_RIGHT case)
2. Identify positions 1 and 4 in the current queue:
   - Position 1: R51
   - Position 4: B68
3. Apply the K3/BOTH_RIGHT rule: Swap positions 1 and 4
4. Construct the new queue with swapped elements:
   - New position 1: B68 (previously at position 4)
   - New position 4: R51 (previously at position 1)
   - All other positions remain unchanged

## Cautions
- This rule is specific to the observed behavior in `state-prediction-q05-h06` and may not generalize to other instances
- No evidence exists for K3 behavior when G cards are in BOTH_LEFT or SPLIT positions
- Always verify against current observations if multiple rules could apply

Current observations and environment feedback always override this skill.