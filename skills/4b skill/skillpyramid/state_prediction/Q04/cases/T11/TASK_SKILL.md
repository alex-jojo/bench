# Color-Driven Card Rearrangement for K2 (Green) - BOTH_LEFT

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K2 (Green) with BOTH_LEFT case, swapping Green cards within the left half.

## Possible Strategies
1. Identify the two Green cards in the current queue.
2. Check their positions to confirm BOTH_LEFT case (both in positions 1–3).
3. Swap the two Green cards within the left half.
4. Generate the next_state with updated positions.

## Retrieved Lessons
- **K2 (G) - BOTH_LEFT**: Swap Green cards within the left half (positions 1–3) as per color-driven rules.
- **K2 (G) - SPLIT**: Move right Green to front, left Green to end (from h01), but this case is BOTH_LEFT.
- **General Rule**: For BOTH_LEFT, swap cards within the left half (from color-driven skill).

## Execution Checklist
- **Locate Green cards**: Check positions 1–3 for both Green cards.
- **Confirm BOTH_LEFT**: Both Green cards in positions 1–3.
- **Swap Green cards**: Exchange positions of the two Green cards in the left half.
- **Generate next_state**: Update the queue with swapped Green cards.

## Cautions
- Ensure the two Green cards are indeed in the left half before swapping.
- No action is taken if the cards are not in the expected positional relationship.
- Current rules apply only to the specified case; other cases (e.g., SPLIT) may require different logic.

Current observations and environment feedback always override this skill.