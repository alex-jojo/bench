# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 (Red) when both R cards are in the left half (BOTH_LEFT case).

## Possible Strategies
1. Confirm the position case (BOTH_LEFT) for Red cards.
2. Apply K2/R-specific movement rules for BOTH_LEFT case.
3. Predict the resulting queue state.

## Retrieved Lessons
- **detect-position-case-and-move**: Use position-case detection to identify card locations and apply movement rules.
- **state-prediction-q08-h17**: For K2/R in BOTH_LEFT, swap the first card in the second half (positions 4–6) to the front, then move the two R cards to positions 2 and 3.
- **state-prediction-q08-h04**: For K2/R in BOTH_RIGHT, swap R cards in the right half. This pattern suggests swapping R cards in the left half for BOTH_LEFT.

## Execution Checklist
1. **Confirm Position Case**: Verify both R cards (R92 and R18) are in positions 1–3.
2. **Apply Movement**:
   - Move the first card in the second half (G1 at position 4) to the front.
   - Swap the two R cards (R92 and R18) to positions 2 and 3.
3. **Resulting Queue**: [G1, R18, R92, B80, B82, G80].

## Cautions
- Movement rules are task-specific and derived from observed patterns. Ensure the position case is correctly identified before applying rules.
- If the queue state differs from expected, recheck position case classification and movement logic.