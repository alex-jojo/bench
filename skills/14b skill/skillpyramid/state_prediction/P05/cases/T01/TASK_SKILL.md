# Predict Board State for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with a specific glyph and value in instance P05, applying glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and original value.
2. Apply the glyph-specific transition rule using the original board state.
3. Compute changes to the clicked cell and its neighbors based on the rule and neighbor_table.
4. Apply all changes simultaneously using the original board state before the click.

## Retrieved Lessons
- **state-prediction-p05-h13**: For instance P05, glyph g3 when clicked on 1 flips the clicked cell itself (no neighbor changes). This is supported by evidence from step 2 in trajectory H13.
- **g2-self-toggle-and-g3-right-flip**: For g3, when clicked on 1, the clicked cell is flipped. However, this skill is not specific to instance P05 and may conflict with P05-specific rules.
- **state-prediction-p05-h11**: Conflicting rule for g3 (flips right neighbor on 1), but this is not supported by P05-specific evidence.
- **state-prediction-p05-h16**: Suggests g3 on 1 flips the clicked cell and two right neighbors, but this is not supported by P05 evidence.

## Execution Checklist
1. **Identify clicked cell and value**:
   - Clicked cell: D (row 2, column 1), glyph g3, original value 1.
2. **Apply glyph-specific rule**:
   - For **g3** when clicked on **1** (based on P05-specific evidence in state-prediction-p05-h13):
     - Flip the **clicked cell itself**.
     - **No neighbor changes**.
3. **Compute new board state**:
   - Original board: `100100001` → A=1, B=0, C=0, D=1, E=0, F=0, G=0, H=0, I=1.
   - After flipping D (1 → 0): `100000001`.

## Cautions
- **Rule specificity**: Only apply P05-specific rules (from state-prediction-p05-h13) for this instance. Other skills may describe rules for different instances or conflicting rules.
- **No neighbor changes**: For g3 on 1 in P05, ensure no right neighbor is flipped (unlike some other instances).
- **Boundary checks**: Ensure no out-of-bounds operations (e.g., no right neighbor for column 3).

Current observations and environment feedback always override this skill.