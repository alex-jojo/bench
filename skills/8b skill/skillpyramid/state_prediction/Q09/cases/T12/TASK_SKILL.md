# Predict Queue After K2 Press (BOTH_LEFT Case for B)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with a BOTH_LEFT position case, applying color-specific rearrangement rules.

## Possible Strategies
1. Verify the current positions of B cards to confirm the BOTH_LEFT case.
2. Apply the standardized K2 rearrangement rule for BOTH_LEFT.
3. Generate the next_state by reordering the source positions according to the rule.

## Retrieved Lessons
- **position-based-rearrangement**: Framework for identifying position cases and applying movement rules.
- **state-prediction-q09-h16**: K2 (B) BOTH_LEFT rule: move the rightmost B card to position 6, shifting cards after it left.
- **state-prediction-q09-h04**: K2 (B) BOTH_LEFT example: rightmost B card moves to position 6.

## Execution Checklist
1. **Verify Position Case**: Confirm both B cards are in positions 1–3.
   - Current queue: ["G12", "B91", "B4", "G36", "R10", "R21"]
   - B cards at positions 2 ("B91") and 3 ("B4") → BOTH_LEFT case.

2. **Apply K2 Rule for BOTH_LEFT**:
   - Move the rightmost B card (position 3: "B4") to position 6.
   - Shift cards from positions 4–6 left by one position.

3. **Generate next_state**:
   - Original positions 4–6: "G36" (4), "R10" (5), "R21" (6).
   - After shifting: "G36" → 4, "R10" → 5, "R21" → 6.
   - Insert "B4" at position 6.

## Cautions
- Ensure the same rule is applied for K2/BOTH_LEFT consistently.
- Verify the position case before applying rules.
- Account for fixed queue card IDs (positions 1–6).

Current observations and environment feedback always override this skill.