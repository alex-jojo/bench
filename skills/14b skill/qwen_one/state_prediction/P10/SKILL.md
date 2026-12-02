

### Glyph g1 Transition Rule

**Supporting Evidence:**
- **Trajectory H02**: Clicking button B (g1) when it was 0 toggled it to 1 and adjacent cells (A, C, D, E) from 1 to 1 (no change) or 1 to 1. This inconsistency suggests that the effect might depend on the board state or neighboring glyphs.
- **Trajectory H07**: Clicking button B (g1) when it was 0 toggled only B itself, with no changes to adjacent cells. This contradicts the earlier example, indicating uncertainty in the rule.

**Application Procedure:**
- When clicking a g1 cell:
  - If the cell is **0**, toggle it and **adjacent cells** (up, down, left, right). However, this may not always apply consistently (e.g., H07 shows only the cell toggled).
  - If the cell is **1**, toggle only the cell itself (e.g., H02's first step where clicking H toggled H from 1 to 0).

**Uncertainty:**
- Inconsistent behavior observed across trajectories. Further data is needed to resolve discrepancies between examples like H02 and H07.

---

### Glyph g2 Transition Rule

**Supporting Evidence:**
- **Trajectory H02**: Clicking button E (g2) when it was 1 toggled it to 0 and also toggled B (row1, col2) from 0 to 1. This suggests a possible vertical (up/down) influence.
- **Trajectory H06**: Clicking button F (g2) when it was 1 toggled it to 0 and also toggled C (row1, col3) from 1 to 1 (no change). This contradicts the earlier example, indicating variability.

**Application Procedure:**
- When clicking a g2 cell:
  - If the cell is **1**, toggle it and the **cell directly above** (e.g., H02: E toggled B).
  - If the cell is **0**, toggle only the cell itself (e.g., H06: F toggled itself only).

**Uncertainty:**
- Inconsistent behavior observed. The effect may depend on the cell's position or neighboring glyphs, requiring further validation.

---

### Glyph g3 Transition Rule

**Supporting Evidence:**
- **Trajectory H01**: Clicking button I (g3) when it was 1 toggled it to 0. Clicking I again when it was 0 toggled it back to 1. This suggests a simple toggle of the cell itself.
- **Trajectory H02**: Clicking button H (g1) and C (g1) showed no g3 influence, but other trajectories (e.g., H13) showed g3 toggling only the clicked cell.

**Application Procedure:**
- When clicking a g3 cell:
  - Toggle the **cell itself** regardless of its value (0 or 1). No adjacent cells are affected.

**Uncertainty:**
- No evidence of neighbor influence for g3. All observed changes involved only the clicked cell.

---

### Summary of Rules

- **g1**: Toggle the cell itself if **1**; toggle the cell and adjacent cells if **0** (inconsistent examples suggest further study).
- **g2**: Toggle the cell and the cell above if **1**; toggle only the cell if **0** (inconsistent examples suggest further study).
- **g3**: Toggle the cell itself regardless of value (no neighbor influence observed).

**Note:** The rules for g1 and g2 require additional data to resolve inconsistencies. The rule for g3 is well-supported by observations.