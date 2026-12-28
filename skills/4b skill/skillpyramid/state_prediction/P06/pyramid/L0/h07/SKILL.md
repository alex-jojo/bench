---
name: state-prediction-p06-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked (original value **0**), the cell **flips to 1**, and the **right and below neighbors** (if they exist) **flip** based on their original values.
- **Evidence**:
  - Clicking **E** (g1, original 0) flips E to 1 and affects F (right) and H (below), both flipping from 1 to 0.
  - Clicking **G** (g1, original 0) flips G to 1 and affects H (right), flipping from 1 to 0.
  - Clicking **I** (g1, original 0) flips I to 1 with no neighbors to affect.

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked (original value **1**), the cell **flips to 0**, and the **left neighbor** (if it exists) **flips** based on its original value.
- **Evidence**:
  - Clicking **C** (g2, original 1) flips C to 0 and affects B (left), flipping from 1 to 0.
  - No other instances of g2 being clicked in the trajectory, but the rule is consistent with the observed behavior.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked (original value **1**), the cell **flips to 0**, and the **right and below neighbors** (if they exist) **flip** based on their original values.
- **Evidence**:
  - Clicking **B** (g3, original 1) in a hypothetical scenario would flip B to 0 and affect C (right) and A (below), but this is not directly observed.
  - Indirect evidence from the third step: clicking **C** (g2, original 1) affects **B** (g3, original 1), flipping it to 0, suggesting g3 cells flip when adjacent to g2 cells with original value 1.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - **g1 (0)**: Flip the cell and affect right/below neighbors.
   - **g2 (1)**: Flip the cell and affect left neighbor.
   - **g3 (1)**: Flip the cell and affect right/below neighbors.
4. **Update all affected cells** simultaneously using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.

---

### Uncertainties
- The rule for **g3** is inferred from indirect evidence (e.g., B flipping when adjacent to C). Further clicks on g3 cells would clarify the rule.
- The behavior of g3 cells may depend on their position relative to other glyphs, but this is not explicitly confirmed.
