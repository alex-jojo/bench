# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a unified framework for color-inspection-triggered queue rearrangements, enabling hierarchical reuse of patterns without merging or replacing individual skills.

## Possible Strategies
1. Identify the color associated with K3 (B).
2. Locate both B cards in the current queue.
3. Verify their positions match BOTH_LEFT case (both in positions 1-3).
4. Apply the rearrangement rule for K3 and BOTH_LEFT: swap the two B cards with the two Red cards in the right half (positions 4-6).
5. Generate the predicted queue state.

## Retrieved Lessons
- **color-based-queue-manipulation**: Abstract framework for color-based queue rearrangements.
- **state-prediction-q03-h09**: Specific rules for K3 (B) in BOTH_LEFT: swap B cards with Red cards in the right half.
- **key-press-rearrangement-color-queue-pattern**: General pattern for color-based key presses.

## Execution Checklist
- **Locate B cards**: Current queue is [B99, R40, B45, G25, R51, G5]. B cards are at positions 1 and 3 (BOTH_LEFT).
- **Apply rule**: Swap B99 (position 1) with R51 (position 5), and B45 (position 3) with R40 (position 2).
- **Generate new queue**: [R40, B99, R51, G25, B45, G5].

## Cautions
- Ensure the color assigned to K3 is B and the case (BOTH_LEFT) correctly identifies the positions of the B cards.
- Verify that the rearrangement rule aligns with observed patterns in lower-level skills.
- Current observations and environment feedback always override this skill.