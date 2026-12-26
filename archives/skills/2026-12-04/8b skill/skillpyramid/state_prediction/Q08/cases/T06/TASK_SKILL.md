# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Red) with a BOTH_RIGHT position case.

## Possible Strategies
1. Confirm R card positions match BOTH_RIGHT case (positions 4–6).
2. Apply shared position-case detection logic for K2/R.
3. Predict queue state after rearrangement using observed movement patterns.

## Retrieved Lessons
- **detect-position-case-and-move**: Use position-case detection to identify card locations and apply movement rules.
- **state-prediction-q08-h17**: For K2/R in BOTH_RIGHT, swap the first card in the first half (positions 1–3) to position 2, then move R cards to positions 1 and 6.
- **state-prediction-q08-h04**: Observed movement for K2/R in BOTH_RIGHT involves swapping leftmost R to front and adjusting other cards.

## Execution Checklist
1. **Verify Position Case**: Confirm R cards are in positions 4–6 (current queue: R87 at 4, R96 at 5).
2. **Apply Movement Rules**:
   - Swap first card in first half (G47 at 1) to position 2.
   - Move R cards to positions 1 and 6.
3. **Resulting Queue**:
   - Position 1: R87 (moved from 4)
   - Position 2: G47 (swapped from 1)
   - Position 3: G18 (unchanged)
   - Position 4: B8 (unchanged)
   - Position 5: B59 (unchanged)
   - Position 6: R96 (moved from 5)

## Cautions
- Assumes position-case consistency; verify card positions before applying movement rules.
- Movement rules are task-specific and derived from observed patterns.
Current observations and environment feedback always override this skill.