

# **Skill for P01: Board Transition Rules**

## **Glyph Transition Rules**

### **g1 (Buttons A, H, I)**  
- **Rule**: Clicking a g1 cell **toggles its value** (0 ↔ 1).  
- **Evidence**:  
  - Clicking **A** (g1, 1 → 0) and **H** (g1, 0 → 1) toggles itself.  
  - No neighbor changes observed.  
- **Application**:  
  - Flip the clicked g1 cell.  
  - **No neighbor interactions**.  

---

### **g2 (Buttons E, F, G)**  
- **Rule**: Clicking a g2 cell **toggles its value** (0 ↔ 1).  
- **Evidence**:  
  - Clicking **E** (g2, 0 → 1) and **G** (g2, 1 → 0) toggles itself.  
  - No neighbor changes observed.  
- **Application**:  
  - Flip the clicked g2 cell.  
  - **No neighbor interactions**.  

---

### **g3 (Buttons B, C, D)**  
- **Rule**:  
  - **If the clicked cell is 1**: Toggle itself and the **left neighbor** (if exists).  
  - **If the clicked cell is 0**: Toggle itself only.  
- **Evidence**:  
  - Clicking **B** (g3, 1 → 0) toggles **B** and **A** (left neighbor).  
  - Clicking **D** (g3, 1 → 0) toggles **D** only (no left neighbor).  
  - Clicking **C** (g3, 0 → 1) toggles **C** only.  
- **Application**:  
  - Check the clicked cell's value:  
    - **1**: Toggle itself and left neighbor (if within bounds).  
    - **0**: Toggle itself only.  
  - **Boundary handling**: Ignore out-of-bounds neighbors.  

---

## **Application Procedure**  
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Clicked Cell State**:  
   - **g1 or g2**: Flip the clicked cell.  
   - **g3**:  
     - If the clicked cell is **1**, flip itself and the **left neighbor** (if exists).  
     - If the clicked cell is **0**, flip itself only.  
3. **Simultaneous Updates**: Apply all changes using the **original board state** before the click.  
4. **Boundary Handling**:  
   - For g3, ignore left neighbor if the cell is in the **leftmost column** (e.g., **A**).  
   - For g1/g2, no neighbor interactions.  

---

## **Unresolved Cases**  
1. **g3 When Clicked as 0**:  
   - No evidence confirms whether g3 cells clicked as 0 affect other cells.  
   - The rule assumes only self-toggling, but this may be incomplete.  
2. **Neighbor Scope for g3**:  
   - The rule specifies left neighbor, but other stencils (e.g., right, up, down) are untested.  
3. **Boundary Conditions for g3**:  
   - Conflicting evidence in steps (e.g., **D** click toggles only itself, while **C** click toggles left neighbor).  
   - May depend on specific board configurations.  

---

## **Example Predictions**  
- **Scenario**: Click **C** (g3, 1) on a board where **B** is 1.  
  - **Result**: **C** → 0, **B** → 0.  
- **Scenario**: Click **D** (g3, 1) on a board where **C** is 0.  
  - **Result**: **D** → 0 (no left neighbor).  

---

## **Notes**  
- All rules apply **simultaneously** using the **original board state**.  
- **Chained clicks** and **boundary clipping** are enforced.  
- **Terminal reward** depends on matching the goal state after all clicks.  

This skill synthesizes the most consistent rules from the provided sources, resolving conflicts by prioritizing evidence of self-toggling for g1/g2 and left-neighbor toggling for g3 (when 1). Unresolved cases are explicitly noted for transparency.