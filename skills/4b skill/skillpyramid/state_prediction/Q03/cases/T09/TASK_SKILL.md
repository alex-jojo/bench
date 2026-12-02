# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color G) with case BOTH_RIGHT, applying color-based positional rules.

## Possible Strategies
1. Identify the two G cards in the queue.
2. Confirm they are in the right half (positions 4–6) for BOTH_RIGHT case.
3. Apply K1's G-color rearrangement rule: swap G cards with left half (positions 1–3) cards.
4. Generate the predicted queue state.

## Retrieved Lessons
- **color-based-card-rearrangement**: Use positional rules (BOTH_RIGHT) to swap G cards with left half cards.
- **state-prediction-q03-h03**: For K1 (G) in BOTH_RIGHT, swap G cards with left half (positions 1–2) cards.

## Execution Checklist
1. **Locate G cards**: Identify positions of G21 (pos4) and G72 (pos5) in the current queue.
2. **Confirm case**: Both G cards are in positions 4–6 → BOTH_RIGHT.
3. **Apply rule**: Swap G cards (pos4,5) with left half cards (pos1,2).
4. **Generate new queue**:
   - New pos1: G21 (from pos4)
   - New pos2: G72 (from pos5)
   - New pos4: B25 (from pos1)
   - New pos5: B32 (from pos2)
   - Keep pos3 (R18), pos6 (R62) unchanged.

## Cautions
- Ensure consistent application of rearrangement rules for same key/case combinations.
- Verify that the terminal reward (1) is achieved if the queue matches the goal state.
- Current observations and environment feedback always override this skill.