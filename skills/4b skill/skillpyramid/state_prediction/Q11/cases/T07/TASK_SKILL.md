# Color-Driven Card Rearrangement Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To predict the queue state after pressing K2 (G) with SPLIT case by rearranging G cards based on their positions.

## Possible Strategies
1. Identify the two G cards in the queue.
2. Determine their positions relative to the SPLIT case (one in left half, one in right half).
3. Apply the color-specific rule for SPLIT: swap the right G card with the card immediately before it in the right half.

## Retrieved Lessons
- **K2 (G) with SPLIT**: Swap the right G card with the card before it in the right half (as observed in trajectory H10 and H09).
- **Case consistency**: SPLIT case requires one G card in left half (positions 1–3) and one in right half (positions 4–6).

## Execution Checklist
1. **Identify G cards**: Check positions of both G cards in the current queue.
   - Current queue: G11 (position 1), G31 (position 5).
2. **Determine case**: Confirm SPLIT (one in left, one in right).
3. **Apply rule**: Swap the right G card (position 5) with the card before it (position 4, B56).
   - Resulting queue: G11, R53, B53, G31, B56, R70.

## Cautions
- Case rules are fixed per key instance; ensure consistent application.
- Pressing K2 with SPLIT always swaps the right G card with the preceding card in the right half.
- Current observations and environment feedback always override this skill.