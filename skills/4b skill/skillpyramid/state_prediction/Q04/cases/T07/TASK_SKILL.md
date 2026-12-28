# Color-Driven Card Rearrangement for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Red) with BOTH_LEFT case by identifying and swapping Red cards in the left half.

## Possible Strategies
1. Identify the color (R for K1).
2. Locate both Red cards in the queue.
3. Verify their positions (BOTH_LEFT: both in positions 1–3).
4. Apply the rearrangement rule (swap Red cards within the left half).
5. Generate the new queue state.

## Retrieved Lessons
- **color-driven-card-rearrangement**: General framework for color-specific card repositioning based on key-activated branch rules (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **state-prediction-q04-h05**: K1 (R) swaps first and last cards when both Red cards are in the right half (BOTH_RIGHT), but no direct rule for BOTH_LEFT is provided.

## Execution Checklist
1. **Identify the color**: K1 corresponds to Red (R).
2. **Locate Red cards**: Check positions of both Red cards in the current queue.
3. **Verify case**: Confirm both Red cards are in positions 1–3 (BOTH_LEFT).
4. **Apply rule**: Swap the two Red cards within the left half (positions 1–3).
5. **Generate new queue**: Rearrange the queue according to the swap.

## Cautions
- Rules may vary based on state; verify positions and case before applying rearrangement.
- No direct rule exists for K1 in BOTH_LEFT in the provided evidence, so rely on general swapping within the left half.
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.