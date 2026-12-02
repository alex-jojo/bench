# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G in BOTH_RIGHT case, based on color-driven rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Apply the BOTH_RIGHT rule: swap the two G cards if they are in positions 4–6.
3. Predict the resulting queue after the swap.

## Retrieved Lessons
- **BOTH_RIGHT Rule**: When both cards of the key's color are in positions 4–6, they are swapped (state-prediction-q10-h10).
- **Color-Specific Swap**: Each key press swaps the two cards of its assigned color (state-prediction-q10-h04).
- **Position-Based Rearrangement**: The exact swap depends on the cards' initial positions (state-prediction-q10-h16).

## Execution Checklist
1. **Confirm Inspection Color**: K1 is assigned to color G.
2. **Verify Case**: Both G cards are in positions 4–6 (BOTH_RIGHT).
3. **Locate G Cards**: Identify G89 (position 4) and G21 (position 6).
4. **Apply Rearrangement Rule**: Swap the two G cards (positions 4 and 6).
5. **Predict Resulting Queue**: After swapping, the queue becomes [B73, R34, R88, G21, B32, G89].

## Cautions
- Assumes the BOTH_RIGHT rule consistently swaps the two G cards.
- No external factors affect the queue beyond the specified rules.
- Current observations and environment feedback always override this skill.