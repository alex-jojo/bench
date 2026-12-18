---
name: state-prediction-p02-h20
description: |
  Skill for P02: Button Transition Rules with Toggle Cell Reuse
---

# Skill for P02: Button Transition Rules

## Glyph Transition Rules

### g1
**Rule:**  
- **If clicked cell is 1:** [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle] and toggle the cell to the right (if it exists).  
- **If clicked cell is 0:** [reuse skill: toggle-cell | when: clicked cell is 0 | provides: toggle].  

**Evidence:**  
- Clicking **A (g1)** when it was **1** toggled **A** and **D** (right neighbor).  
- Clicking **F (g1)** when it was **0** toggled **F**.  

---

### g2
**Rule:**  
- [reuse skill: toggle-cell | when: always | provides: toggle].  

**Evidence:**  
- Clicking **C (g2)** when it was **1** toggled **C**.  
- Clicking **D (g2)** when it was **0** toggled **D**.  

---

### g3
**Rule:**  
- **If clicked cell is 1:** [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle] and toggle the cell to the right (if it exists).  
- **If clicked cell is 0:** [reuse skill: toggle-cell | when: clicked cell is 0 | provides: toggle].  

**Evidence:**  
- Clicking **G (g3)** when it was **1** toggled **G** and **H** (right neighbor).  
- Clicking **G (g3)** when it was **0** toggled **G**.  

---

## Application Procedure

1. **Identify the clicked cell's glyph** (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph:**  
   - For **g1/g3**:  
     - If the cell is **1**, [reuse skill: toggle-cell | when: clicked cell is 1 | provides: toggle] and toggle the right neighbor (if exists).  
     - If the cell is **0**, [reuse skill: toggle-cell | when: clicked cell is 0 | provides: toggle].  
   - For **g2**:  
     - [reuse skill: toggle-cell | when: always | provides: toggle].  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at board boundaries** (e.g., no right neighbor for column 3).  

---

## Unresolved Cases

- **Boundary Conditions:** For cells in the last column (e.g., I), the "right neighbor" rule (for g1/g3) would not apply.  
- **Neighbor Interactions:** The rules assume only the right neighbor is affected, but no other neighbor interactions are observed in the trajectory.
