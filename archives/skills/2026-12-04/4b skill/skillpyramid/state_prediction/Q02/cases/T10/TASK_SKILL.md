# Key-Color Position-Based Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Rearranges two cards of the inspected color (B, G, or R) based on their positions in the queue when a key (K1, K2, or K3) is pressed.

## Possible Strategies
1. Identify the color of the pressed key (B, G, or R).
2. Locate the two cards of the inspected color in the queue.
3. Determine their positions:
   - BOTH_LEFT: Both cards are in positions 1–3.
   - BOTH_RIGHT: Both cards are in positions 4–6.
   - SPLIT: One card is in positions 1–3, and the other is in 4–6.
4. Apply the rearrangement rule based on the positions:
   - BOTH_LEFT: Swap the two cards to balance their positions in the left half.
   - BOTH_RIGHT: Swap the two cards to balance their positions in the right half.
   - SPLIT: Swap the two cards to balance their positions across the halves.

## Retrieved Lessons
- **key-color-position-based-rearrangement**: Rearranges two cards of the inspected color based on their positions and case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q02-h03**: When both cards are in the left half (BOTH_LEFT), swap them to balance their positions.
- **state-prediction-q02-h19**: Key presses swap the two cards of the inspected color when they are in the same half.

## Execution Checklist
1. **Identify the inspected color**: K1 corresponds to color B.
2. **Locate the two B cards**: In the initial queue, B48 (position 1) and B31 (position 2).
3. **Determine the case**: Both B cards are in positions 1–3 → CASE: BOTH_LEFT.
4. **Apply the rearrangement rule**: Swap the two B cards to balance their positions in the left half.
5. **Generate the new queue**: Swap B48 and B31 to produce [B31, B48, R77, G63, R86, G1].

## Cautions
- The same key and case always use the same rearrangement rule.
- A press that leaves the queue unchanged still costs one action.
- The action must be performed within the budget, even if the queue does not change.
- The rules may vary based on the specific key and case, so adapt the strategy to the current observation.

Current observations and environment feedback always override this skill.