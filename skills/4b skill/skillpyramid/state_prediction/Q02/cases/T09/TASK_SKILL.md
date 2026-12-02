# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rearranges two cards of the inspected color (R) based on their positions in the queue when a key (K3) is pressed.

## Possible Strategies
1. Identify the color of the pressed key (R).
2. Locate the two cards of the inspected color (R) in the queue.
3. Determine their positions: both in the left half (positions 1–3).
4. Apply the rearrangement rule for BOTH_LEFT: swap the two R cards within the left half.

## Retrieved Lessons
- **key-color-position-based-rearrangement**: Rearranges cards based on color and position cases.
- **state-prediction-q02-h19**: Swaps cards of the inspected color when both are in the left half.
- **state-prediction-q02-h03**: Moves cards to balance positions based on case (BOTH_LEFT/SPLIT/BOTH_RIGHT).

## Execution Checklist
- **Identify color**: K3 → R.
- **Locate R cards**: R13 (pos2), R6 (pos3).
- **Position check**: Both in left half (positions 2–3).
- **Apply BOTH_LEFT rule**: Swap R13 and R6 to maintain left half positions.

## Cautions
- Ensure the action is performed within the budget.
- The queue remains unchanged if no rearrangement is needed, but the action still costs one step.
- Verify that the rule applies consistently across all cases.

Current observations and environment feedback always override this skill.