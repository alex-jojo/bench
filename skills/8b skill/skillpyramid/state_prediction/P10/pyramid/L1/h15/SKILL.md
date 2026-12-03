---
name: state-prediction-p10-h15
description: |
  Skill: Transition Rules for Glyphs with Cell Toggle Reuse
---

### Skill: Transition Rules for Glyphs with Cell Toggle Reuse

#### **g1**  
**Rule**: Clicking a g1 cell [reuse skill: toggle-cell-value | when: cell is g1 | provides: value toggle] and toggles the cell **to the right** (if exists) and the cell **below** (if exists) only if the cell was **1**.  
**Supporting Evidence**:  
- Clicking **B** (g1, 1) toggled it to 0 (step 1).  
- Clicking **H** (g1, 0) toggled it to 1 (step 6).  
- No neighboring cells were affected in these steps.  
**Applicability**: Applies to all g1 cells. No neighboring cells are toggled unless specified by glyph-specific rules.  

---

#### **g2**  
**Rule**: Clicking a g2 cell [reuse skill: toggle-cell-value | when: cell is g2 | provides: value toggle]. If the cell was **1**, it also toggles the cell **to the right** (if exists) and the cell **below** (if exists). If the cell was **0**, only the cell itself is toggled.  
**Supporting Evidence**:  
- Clicking **E** (g2, 1) toggled itself (E), right (F), and below (H) (step 4).  
- Clicking **G** (g2, 0) toggled only itself (step 5).  
**Applicability**: Applies to all g2 cells. Neighboring cells are toggled based on the cell's state and boundary conditions.  

---

#### **g3**  
**Rule**: Clicking a g3 cell [reuse skill: toggle-cell-value | when: cell is g3 | provides: value toggle] and toggles the cell **to the right** (if exists) and the cell **below** (if exists) only if the cell was **1**.  
**Supporting Evidence**:  
- Clicking **I** (g3, 1) toggled it to 0 (step 3).  
- No neighboring cells were affected in this step.  
**Applicability**: Applies to all g3 cells. No neighboring cells are toggled unless specified by glyph-specific rules.  

---

### **Unresolved Cases**  
- **Boundary Conditions for g2**: If a g2 cell is on the edge (e.g., rightmost or bottom row), the rule implies toggling only valid neighbors. For example, clicking a g2 cell in the bottom-right corner would toggle itself and no other cells.  
- **Multiple Clicks**: The effect of repeated clicks on the same cell (e.g., toggling a g1 cell twice) is not tested in the provided trajectory.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's state** before the click (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - For **g1/g3**: [reuse skill: toggle-cell-value | when: cell is g1/g3 | provides: value toggle].  
   - For **g2**:  
     - [reuse skill: toggle-cell-value | when: cell is g2 | provides: value toggle].  
     - If the cell was **1**, toggle the cell **to the right** (if exists) and the cell **below** (if exists).  
     - If the cell was **0**, no additional toggles.  
4. **Simultaneously apply changes** using the original board state.  

This skill is derived from the observed transitions in the trajectory and applies to all boards and goals.
