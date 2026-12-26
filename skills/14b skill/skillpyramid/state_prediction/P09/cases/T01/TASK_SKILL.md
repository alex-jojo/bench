# Predict Board State for Instance P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button with a known glyph and initial value, using glyph-specific transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value.
2. Retrieve the transition rule for the glyph based on the clicked value.
3. Apply the rule to the clicked cell and its neighbors using the original board state.
4. Clip changes at board boundaries and apply all changes simultaneously.

## Retrieved Lessons
- **state-prediction-p09-h08**: For g2, when clicked with value 1, flip self and left neighbor (if exists).
- **state-prediction-p09-h03**: For g2, when clicked with value 1, flip self, up, and left neighbors (if exists).
- **state-prediction-p09-h17**: For g2, when clicked with value 1, flip self and left neighbor (if left neighbor is 0).
- **state-prediction-p09-h20**: For g2, when clicked with value 1, flip self, up, and left neighbors.

## Execution Checklist
1. **Identify the clicked cell** (F, row 2, column 3) and its glyph (g2) and value (1).
2. **Retrieve the transition rule** for g2 when clicked value is 1:
   - Flip self (F) and left neighbor (E).
   - Clip at boundaries (no right/down neighbors for F).
3. **Apply changes simultaneously** using original board state:
   - Original board: `110101011` → A=1, B=1, C=0, D=1, E=0, F=1, G=0, H=1, I=1.
   - Flip F (1→0) and E (0→1).
4. **Compute new board state**:
   - A=1, B=1, C=0
   - D=1, E=1, F=0
   - G=0, H=1, I=1 → New state: `110110011`.

## Cautions
- Conflicting rules for g2 exist in retrieved skills (e.g., some mention up neighbors, others do not). This solution uses the most consistent rule from h08 and h17.
- Ensure neighbor stencils and value tables are correctly interpreted.
- Boundary clipping must be enforced to avoid out-of-bounds errors.

Current observations and environment feedback always override this skill.