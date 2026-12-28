---
name: state-prediction-p02-h08
description: |
  Skill Output
---

### Skill Output

**Supported Rules:**

- **Glyph g1:**  
  - Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `F` (g1) toggles its value from 0 → 1 (Step 1), and clicking `F` again toggles it from 1 → 0 (Step 3). Neighbors remain unchanged in all cases.

- **Glyph g2:**  
  - Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `C` (g2) toggles its value from 1 → 0 (Step 2), and clicking `D` (g2) toggles it from 1 → 0 (Step 4). Neighbors remain unchanged.

- **Glyph g3:**  
  - Clicking a cell with glyph `g3` flips its value (0 → 1 or 1 → 0).  
  - Neighbors are **not affected** by the click.  
  - **Evidence:** Clicking `B` (g3) toggles its value from 1 → 0 (Step 5). Neighbors remain unchanged.

**Application Procedure:**  
For any cell with glyph `g1`, `g2`, or `g3`:  
1. Check the cell's current value (0 or 1).  
2. Flip the cell's value (0 → 1 or 1 → 0).  
3. **No changes** occur to neighboring cells.  
4. Apply this rule simultaneously to all cells in the board.  

**Unresolved Cases:**  
- The problem states that the same glyph may affect neighbors differently based on the cell's value, but the provided trajectory does not include such scenarios.  
- No evidence exists to distinguish between more complex rules (e.g., neighbor-dependent effects) and the simple flip rule.  

**Citations:**  
- Trajectory ID `H08` confirms that all glyphs (`g1`, `g2`, `g3`) behave consistently as flip rules.  
- The terminal reward of 1 in the final step validates that the sequence of clicks (based on flip rules) achieves the goal.
