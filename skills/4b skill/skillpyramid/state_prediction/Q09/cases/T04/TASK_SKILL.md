# Key-Driven Color-Position Rearrangement for K1 (R) with BOTH_RIGHT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color R) with positional case BOTH_RIGHT.

## Possible Strategies
1. Identify the two R cards in the queue.
2. Confirm they are in positions 4-6 (BOTH_RIGHT).
3. Apply the rule: move both R cards to the left half (positions 1-3).
4. Simulate the rearrangement by swapping R cards with cards in the left half.

## Retrieved Lessons
- When both cards are in the right half (BOTH_RIGHT), they are moved to the left half.
- The same key and positional case use the same rearrangement rule.
- The queue must remain consistent with color and position-based logic.

## Execution Checklist
- **Identify R cards**: Locate R91 (position 5) and R87 (position 6).
- **Confirm positional case**: Both in positions 4-6 → BOTH_RIGHT.
- **Apply rearrangement rule**: Move R cards to left half (positions 1-3).
- **Simulate movement**: Swap R cards with cards in the left half (positions 1-3).

## Cautions
- The exact positions of the R cards in the left half depend on the existing cards.
- The queue must remain consistent with the color and position-based logic.
- Current observations and environment feedback always override this skill.