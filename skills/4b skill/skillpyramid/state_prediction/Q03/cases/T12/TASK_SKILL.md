# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with R inspection and BOTH_RIGHT case, applying color-based rearrangement rules.

## Possible Strategies
1. Identify the key's color (R for K2).
2. Locate both R cards in the queue.
3. Determine the positional rule (BOTH_RIGHT).
4. Apply the rearrangement rule: swap R cards with the left half (positions 1-3) cards.
5. Output the resulting queue.

## Retrieved Lessons
- **color-based-card-rearrangement**: Rearrangement rules are consistent per key-case pairing.
- **state-prediction-q03-h03**: For K2 (R) with BOTH_RIGHT, swap R cards with left half cards.

## Execution Checklist
- **Confirm inspection color is R** (K2's color).
- **Locate both R cards** in positions 4-6 (current queue: R70 at 5, R65 at 6).
- **Apply BOTH_RIGHT rule**: Swap R cards (positions 5 and 6) with left half cards (positions 1 and 2).
- **Swap cards**:
  - R70 (position 5) ↔ G69 (position 1)
  - R65 (position 6) ↔ G61 (position 2)
- **Output new queue**: [R70, R65, B8, B9, G69, G61]

## Cautions
- Rearrangement rules are consistent per key-case pairing.
- Action costs one step even if the queue remains unchanged.
- Current observations and environment feedback always override this skill.