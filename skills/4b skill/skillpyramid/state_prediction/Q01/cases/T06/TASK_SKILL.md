# Key-Color Rearrangement Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with red inspection and BOTH_LEFT case, applying swap rules for red cards in positions 1-3.

## Possible Strategies
1. Identify the inspected color (K1: Red) and locate both instances in the queue.
2. Confirm the positional case (BOTH_LEFT) for the red cards.
3. Apply the swap rule for K1 and BOTH_LEFT: exchange the two red cards.
4. Compute the resulting queue after the swap.

## Retrieved Lessons
- **Key-color-rearrangement-rules**: Defines that K1 with BOTH_LEFT requires swapping red cards in positions 1-3.
- **Positional case logic**: Both red cards in first half (positions 1-3) triggers BOTH_LEFT branch.
- **Action consistency**: Same key/case always uses same rule (swap for K1/BOTH_LEFT).

## Execution Checklist
- Confirm inspected color is Red (K1).
- Locate both Red cards in the queue: R78 (pos 1), R5 (pos 3).
- Verify both Red cards are in positions 1-3 (BOTH_LEFT case).
- Swap the two Red cards (R78 ↔ R5).
- Update queue to: [R5, B27, R78, G83, B43, G55].

## Cautions
- No concrete actions are defined due to empty action space. This skill only provides predictive logic.
- Assumes the same key/case rule applies consistently across all trajectories.
- If Red cards are adjacent or in different positions, the branch classification may change.
- Current observations and environment feedback always override this skill.