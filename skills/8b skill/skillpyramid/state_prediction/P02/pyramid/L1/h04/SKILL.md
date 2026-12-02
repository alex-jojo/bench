---
name: state-prediction-p02-h04
description: |
  Skill for Glyph Transition Rules with Reused Toggle Operation
---

### Skill for Glyph Transition Rules with Reused Toggle Operation

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph **g1** toggles **only itself** (0 ↔ 1).  
**Evidence**:  
- Clicking **A (g1)** in the initial state (0) toggles it to 1, with no changes to adjacent cells (step 1).  
- Clicking **C (g2)** later toggles itself (step 4), but this is for g2.  
**Applicability**: Applies to all g1 cells, regardless of their state before the click.  
**Unresolved**: No evidence of g1 affecting adjacent cells.  

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph **g2** toggles **only itself** (0 ↔ 1).  
**Evidence**:  
- Clicking **E (g2)** in the initial state (0) toggles it to 1, with no changes to adjacent cells (step 2).  
- Clicking **C (g2)** later toggles itself (step 4).  
**Applicability**: Applies to all g2 cells, regardless of their state before the click.  
**Unresolved**: No evidence of g2 affecting adjacent cells.  

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph **g3** toggles **itself and adjacent cells** (up, down, left, right). If the cell is at the edge, only existing adjacent cells are toggled.  
**Evidence**:  
- Clicking **G (g3)** in state 1 toggles itself (to 0) and adjacent cells **F** and **H** (both to 0, step 3).  
- The rule applies to all g3 cells, considering board boundaries.  
**Applicability**: Applies to all g3 cells, regardless of their state before the click.  
**Unresolved**: No evidence of g3 behavior when the cell is 0.  

---

### Application Procedure  
1. **For g1/g2**:  
   - [reuse skill: toggle-cell | when: clicking g1/g2 | provides: isolated cell toggle]  
   - Toggle the clicked cell (0 ↔ 1) using the original board state.  
2. **For g3**:  
   - [reuse skill: toggle-cell | when: clicking g3 | provides: isolated cell toggle]  
   - Toggle the clicked cell (0 ↔ 1) using the original board state.  
   - Toggle adjacent cells (up, down, left, right) using the original board state.  
3. **Simultaneous updates**: All changes are applied based on the original board state before the click.  

### Notes  
- The rules are inferred from the trajectory but do not cover all possible scenarios (e.g., g3 behavior when the cell is 0).  
- The skill assumes that toggling is unconditional for all glyphs, as no evidence contradicts this.  
- The shared `toggle-cell` operation ensures consistent cell inversion without neighbor interference.
