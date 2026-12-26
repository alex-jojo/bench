---
name: state-prediction-p03-h20
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Toggle Reuse
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **When clicked and value is 1**: [reuse skill: toggle-cell-value | when: g1 cell value is 1 | provides: toggle cell value], then toggle the cell to the right and the cell below (if it exists).  
- **When clicked and value is 0**: [reuse skill: toggle-cell-value | when: g1 cell value is 0 | provides: toggle cell value], then toggle only the cell itself.  

**Evidence**:  
- **Step 1**: Clicking B (g1, 1) toggled B, C, and E (right and below).  
- **Step 2**: Clicking H (g1, 1) toggled H and I (right, no cell below).  
- **Step 5**: Clicking B (g1, 0) toggled B only.  

**Application**:  
For a g1 cell, check its value before the click. If it is 1, toggle itself (via `toggle-cell-value`) and the right neighbor, and the cell below (if within bounds). If it is 0, toggle only itself (via `toggle-cell-value`).  

---

## Glyph g2
**Rule**:  
- **When clicked and value is 0**: [reuse skill: toggle-cell-value | when: g2 cell value is 0 | provides: toggle cell value], then toggle only the cell itself.  
- **When clicked and value is 1**: **Unresolved** (no evidence in the trajectory).  

**Evidence**:  
- **Step 8**: Clicking A (g2, 0) toggled A only.  
- No steps involve clicking a g2 cell with value 1.  

**Application**:  
For a g2 cell, if its value is 0 before the click, toggle itself (via `toggle-cell-value`). If its value is 1, the rule is unknown and cannot be inferred from the provided data.  

---

## Glyph g3
**Rule**:  
- **When clicked**: [reuse skill: toggle-cell-value | when: g3 cell is clicked | provides: toggle cell value], then toggle only the cell itself regardless of its value.  

**Evidence**:  
- **Step 3**: Clicking G (g3, 1) toggled G only.  
- **Step 4**: Clicking D (g3, 0) toggled D only.  
- **Step 6**: Clicking G (g3, 0) toggled G only.  

**Application**:  
For a g3 cell, toggle itself (via `toggle-cell-value`) regardless of its value before the click.  

---

## Unresolved Cases
- **g2 when value is 1**: No observed transitions exist to determine the rule.  
- **Boundary Conditions for g1**: The rule assumes the cell below exists; if it does not (e.g., bottom row), only the right neighbor is toggled.  

**Example Prediction**:  
If a new board has a g1 cell (value 1) at position D (row 2, column 1), clicking it would toggle D, E (right), and F (below) via `toggle-cell-value`. If the cell is at position I (row 3, column 3), clicking it would toggle I only (no right or below neighbors) via `toggle-cell-value`.  

**Note**: This skill applies to any board and goal, but unresolved cases (e.g., g2 with value 1) require further observation.
