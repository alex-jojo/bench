# Predict Board State After G2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1, applying glyph-specific transition rules that include toggling the clicked cell and modifying neighboring cells based on the original board state.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and original value (1).
2. Apply the base toggle operation to flip the clicked cell's value.
3. Execute glyph-specific neighbor rules for g2: flip the left neighbor if the clicked cell was 1.
4. Ensure all changes are applied simultaneously using the original board state.

## Retrieved Lessons
- **toggle-clicked-cell**: Flips the clicked cell's value (0↔1) as the base operation.
- **state-prediction-p11-h15**: For g2, if the clicked value is 1, flip the left neighbor.
- **state-prediction-p11-h20**: Confirms g2's value 1 triggers neighbor interactions, though specifics require inference.

## Execution Checklist
- **Verify Glyph**: Confirm clicked cell E has glyph g2.
- **Check Value**: Ensure clicked cell value is 1 (original state: E=1).
- **Apply Toggle**: Flip E from 1 to 0 using the base toggle operation.
- **Modify Neighbor**: Flip left neighbor D (original value 0) to 1.
- **Final State**: Apply changes simultaneously using the original board state.

## Cautions
- Assumes neighbor rules for g2 are defined (left neighbor flip).
- Requires exact neighbor stencil definitions not explicitly provided in context.
- No chained clicks or boundary checks beyond provided rules.

Current observations and environment feedback always override this skill.