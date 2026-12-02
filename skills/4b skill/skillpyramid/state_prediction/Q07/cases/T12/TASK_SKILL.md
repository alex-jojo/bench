# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color B) with position case BOTH_RIGHT, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the queue.
2. Confirm their positions relative to the case rule (BOTH_RIGHT).
3. Apply the rearrangement rule for K1 (B) with BOTH_RIGHT case.
4. Predict the resulting queue state.

## Retrieved Lessons
- **key-press-color-position-adjustment**: Rearrangement rules for K1 (B) with BOTH_RIGHT case: swap cards to positions 3 and 5.
- **state-prediction-q07-h15**: Color-position mapping and case-based execution.
- **state-prediction-q07-h11**: Case-based execution for color-specific rearrangement.

## Execution Checklist
1. **Identify B cards**: Locate both B cards in the current queue.
2. **Check position case**: Confirm both B cards are in positions 4–6 (BOTH_RIGHT).
3. **Apply rearrangement rule**: Swap B cards to positions 3 and 5 (per K1's BOTH_RIGHT rule).
4. **Predict new queue**: Update the queue with the rearranged B cards.

## Cautions
- Position case must match the current queue state before rearrangement.
- Color-specific rules apply consistently for each color.
- Case rule (BOTH_RIGHT) overrides position alone during rearrangement.
- Current observations and environment feedback always override this skill.