---
name: state-prediction-p01-h07
description: |
  Skill for P01 Instance with base toggle operation delegated to toggle-clicked-cell
---

### Skill for P01 Instance

#### Glyph Transition Rules

**g1**  
- **Rule**: [reuse skill: toggle-clicked-cell | when: g1 cell is clicked | provides: cell value toggle]  
- **Evidence**:  
  - Clicking **H** (g1, initially 0) toggles it to 1 (step 4).  
  - Clicking **I** (g1, initially 0) toggles it to 1 (step 3).  
- **Unresolved**: If a g1 cell is 1 and clicked, the rule implies it toggles to 0. No evidence confirms this, but the rule is consistent with the observed behavior.  

**g2**  
- **Rule**: [reuse skill: toggle-clicked-cell | when: g2 cell is clicked | provides: cell value toggle]  
- **Evidence**:  
  - Clicking **G** (g2, initially 1) toggles it to 0 (step 1).  
- **Unresolved**: If a g2 cell is 0 and clicked, the rule implies it toggles to 1. No evidence confirms this, but the rule is consistent with the observed behavior.  

**g3**  
- **Rule**: [reuse skill: toggle-clicked-cell | when: g3 cell is clicked | provides: cell value toggle] and toggle the **left neighbor's value** (if the cell is not on the leftmost column).  
- **Evidence**:  
  - Clicking **C** (g3, initially 1) toggles it to 0 and its left neighbor **B** (initially 1) to 0 (step 2).  
- **Unresolved**: If a g3 cell is 0 and clicked, the rule implies it toggles the cell and its left neighbor. No evidence confirms this, but the rule is consistent with the observed behavior.  

---

#### Application Procedure

1. **Identify the glyph** of the clicked button (e.g., g1, g2, or g3).  
2. **Check the cell's value** before the click:  
   - For **g1** or **g2**: [reuse skill: toggle-clicked-cell | when: g1/g2 cell is clicked | provides: cell value toggle]  
   - For **g3**: [reuse skill: toggle-clicked-cell | when: g3 cell is clicked | provides: cell value toggle] and toggle the **left neighbor's value** (if the cell is not on the leftmost column).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries**: If a cell has no left neighbor (e.g., column 1), only toggle the cell.  

---

#### Unresolved Cases

- **g1/g2**: The rule assumes toggling for both 0 and 1, but no explicit examples of a g1/g2 cell being 0 and clicked are provided.  
- **g3**: The rule assumes toggling of the left neighbor for both 0 and 1, but no explicit examples of a g3 cell being 0 and clicked are provided.
