# Color-Position Queue Rearrangement for K3 (B) with BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (B) with BOTH_RIGHT case, applying color-position-based rearrangement rules.

## Possible Strategies
1. Identify the color (B) and key (K3) associated with the press.
2. Check the positional state of B cards in the current queue.
3. Apply the rearrangement rule for K3 in BOTH_RIGHT case.
4. Verify if the queue changes after the press.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Framework for applying color-position-based rules to key presses.
- **state-prediction-q08-h17**: K3 (B) in SPLIT swaps B cards with position 1, but BOTH_RIGHT cases leave the queue unchanged.
- **state-prediction-q08-h20**: K3 (B) in BOTH_RIGHT does not alter the queue when cards are already in the right half.

## Execution Checklist
- **Locate B cards**: Check positions of B cards in the current queue.
- **Check case**: Confirm both B cards are in positions 4–6 (BOTH_RIGHT).
- **Apply rule**: For K3 in BOTH_RIGHT, the queue remains unchanged.
- **Verify outcome**: Confirm the queue does not change after the press.

## Cautions
- Assumes the same rearrangement rule applies for K3 and BOTH_RIGHT case.
- Valid only when both B cards are in positions 4–6.
- Current observations and environment feedback always override this skill.