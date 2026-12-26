---
name: state-prediction-p05-h10
description: |
  Skill for Glyph Transition Rules with g2 Toggle Reuse
---

### Skill for Glyph Transition Rules with g2 Toggle Reuse

#### **g1 Rule**
- **Rule**: Clicking a g1 cell toggles the cell itself and the cell directly below it (if it exists). If the clicked cell is in the bottom row, only the cell itself is toggled.
- **Evidence**: 
  - Clicking **F** (g1) toggled **F** (from 0 to 1) and **I** (from 0 to 1). This matches the rule of toggling the cell and the cell below.
  - Clicking **I** (g3) toggled itself, but this is not directly evidence for g1. However, the g1 rule is consistent with the observed toggle of F and I.
- **Application**: When clicking a g1 cell, toggle the cell and the cell below it (if within bounds). Use the original board state to determine the toggle.

#### **g2 Rule**
[reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) | provides: toggles g2 cell regardless of state]
- **Evidence**: 
  - Clicking **G** (g2) toggled **G** (from 1 to 0).
  - Clicking **A** (g2) toggled **A** (from 1 to 0).
- **Application**: When clicking a g2 cell, toggle the cell itself. No other cells are affected.

#### **g3 Rule**
- **Rule**: Clicking a g3 cell toggles the cell itself regardless of its current state.
- **Evidence**: 
  - Clicking **I** (g3) toggled **I** (from 1 to 0).
- **Application**: When clicking a g3 cell, toggle the cell itself. No other cells are affected.

---

### **Unresolved Cases**
- **g1 Edge Cases**: The rule assumes that clicking a g1 cell in the bottom row only toggles itself. While this is consistent with the observed data (e.g., clicking **I** (g3) toggles itself), there is no direct evidence for g1 cells in the bottom row. Further testing would confirm this.
- **Boundary Interactions**: The rules do not specify interactions between glyphs (e.g., if a g1 cell is adjacent to a g2 or g3 cell). However, the problem states that transitions are applied independently of glyph interactions.

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Apply Rule**:
   - **g1**: Toggle the clicked cell and the cell directly below it (if within bounds).
   - **g2**: [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell (A, C, G) | provides: toggles g2 cell state]
   - **g3**: Toggle the clicked cell.
3. **Simultaneous Updates**: Apply all changes based on the original board state before the click.
4. **Boundary Handling**: Clip changes at the board edges (e.g., no cell below a bottom-row g1 cell).
