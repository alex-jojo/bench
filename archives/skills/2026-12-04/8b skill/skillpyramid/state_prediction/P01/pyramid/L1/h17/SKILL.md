---
name: state-prediction-p01-h17
description: |
  Glyph Transition Rules with cell toggle reuse
---

## Glyph Transition Rules

### Glyph g1
- **Rule**: Clicking a g1 cell toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells (up, down, left, right) if the cell was 0 before the click. If the cell was 1, clicking it toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells to 0.
- **Evidence**: 
  - Clicking **A (g1)** when it was 0 (initial state) toggled it to 1 (Step 2). 
  - Clicking **A (g1)** again when it was 1 (after Step 4) toggled it back to 0 (Step 4). 
  - Clicking **H (g1)** and **I (g1)** in later steps also toggled their states and adjacent cells. 
- **Boundary Handling**: Cells on the edge (e.g., A, D, G, H, I) only toggle adjacent cells that exist (e.g., A toggles B and D, but not a non-existent cell).

### Glyph g2
- **Rule**: Clicking a g2 cell toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells (up, down, left, right) if the cell was 0 before the click. If the cell was 1, clicking it toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells to 0.
- **Evidence**: 
  - Clicking **E (g2)** when it was 1 (initial state) toggled it to 0 (Step 8). 
  - Clicking **G (g2)** when it was 1 (Step 5) toggled it to 0. 
  - Clicking **F (g2)** and **G (g2)** in other steps also followed this pattern. 
- **Boundary Handling**: Cells on the edge (e.g., E, F, G) toggle adjacent cells within the board boundaries.

### Glyph g3
- **Rule**: Clicking a g3 cell toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells (up, down, left, right) if the cell was 0 before the click. If the cell was 1, clicking it toggles it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells to 0.
- **Evidence**: 
  - Clicking **B (g3)** when it was 0 (initial state) toggled it to 1 (Step 3). 
  - Clicking **B (g3)** again when it was 1 (Step 6) toggled it back to 0. 
  - Clicking **C (g3)** and **D (g3)** in Step 1 and later steps also followed this pattern. 
- **Boundary Handling**: Cells on the edge (e.g., B, C, D) toggle adjacent cells within the board boundaries.

---

## Application Procedure
1. **Identify the Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check the Cell State**: 
   - If the cell is **0**, toggle it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells to **1**.
   - If the cell is **1**, toggle it (via [reuse skill: cell-toggle-rule | when: cell is clicked | provides: toggles cell value]) and its adjacent cells to **0**.
3. **Simultaneous Updates**: Apply all changes based on the original board state before the click.
4. **Boundary Handling**: 
   - For edge cells (e.g., A, D, G, H, I), only toggle existing adjacent cells (e.g., A toggles B and D, but not a non-existent cell above it).
   - For corner cells (e.g., A, G, H, I), toggle adjacent cells that exist (e.g., A toggles B and D, but not diagonals).

---

## Unresolved Cases
- **Uncertainty**: The rules apply consistently to all glyphs based on the observed transitions, but the problem does not provide additional examples to confirm edge cases (e.g., clicking a g1 cell on the corner with all adjacent cells already 0 or 1). 
- **Untested Possibility**: The rules might vary if the board size changes, but the current evidence supports the same rule for all 3x3 boards.
