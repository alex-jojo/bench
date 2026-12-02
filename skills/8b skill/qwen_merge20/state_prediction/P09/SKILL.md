

# Synthesized Skill for Instance P09

## Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's state** (0 or 1) **before** the click.  
3. **Apply the glyph-specific rule** based on the state:  
   - **g1**:  
     - **If 0**: Toggle **itself** and **adjacent cells** (up, down, left, right).  
     - **If 1**: Toggle **itself** and **diagonal cells** (top-left, top-right, bottom-left, bottom-right).  
     - **Edge cells** (e.g., A, D, G, I) only toggle valid adjacent/diagonal cells within bounds.  
   - **g2**:  
     - **If 0**: Toggle **itself** and **left neighbor** (if exists).  
     - **If 1**: Toggle **itself** only.  
   - **g3**:  
     - Toggle **itself** regardless of state.  
4. **Simultaneously update all affected cells** using the **original board state** before the click.  
5. **Clip at boundaries** (e.g., ignore non-existent neighbors for edge cells).  

---

## Conditional Rules  
### **g1**  
- **State 0**: Toggle self + adjacent cells (up/down/left/right).  
  - *Evidence*: Clicking **D (g1, 0)** toggled D, E, and G (adjacent).  
  - *Edge Case*: Clicking **I (g1, 0)** toggles only itself (no right/down neighbors).  
- **State 1**: Toggle self + diagonal cells (top-left, top-right, bottom-left, bottom-right).  
  - *Evidence*: Clicking **E (g1, 1)** toggled E, G, and H (diagonal).  
  - *Edge Case*: Clicking **I (g1, 1)** toggles only itself (no diagonal neighbors).  

### **g2**  
- **State 0**: Toggle self + left neighbor (if exists).  
  - *Evidence*: Clicking **C (g2, 0)** toggled C and B (left).  
- **State 1**: Toggle self only.  
  - *Evidence*: Clicking **A (g2, 1)** toggled A only (no left neighbor).  

### **g3**  
- **State 0 or 1**: Toggle self only.  
  - *Evidence*: Clicking **B (g3, 0)** or **G (g3, 1)** toggled only the cell.  

---

## Unresolved Cases  
1. **g1 Edge Behavior**:  
   - Clicking **I (g1, 1)** toggles only itself, but it's unclear if this is due to edge constraints or a rule exception.  
2. **g2 State 0 with No Left Neighbor**:  
   - Clicking **A (g2, 0)** toggles only itself (no left neighbor), but the rule for g2 when state is 0 may require further testing.  
3. **g3 Neighboring Effects**:  
   - No evidence of g3 affecting adjacent cells, but the rule assumes no such interactions.  

---

## Example Predictions  
**Scenario 1**: Click **D (g1, 0)**  
- **Result**: D toggles to 1, E toggles to 0, G toggles to 0.  
**Scenario 2**: Click **C (g2, 0)**  
- **Result**: C toggles to 1, B toggles to 1.  
**Scenario 3**: Click **G (g3, 1)**  
- **Result**: G toggles to 0.  

---

## Notes  
- **Boundary Handling**: Ignore non-existent neighbors (e.g., no left neighbor for A).  
- **Simultaneous Updates**: All changes are applied based on the original board state before the click.  
- **Unresolved Rules**: g1 and g2 rules for edge cases may vary; further testing is required.  

This skill synthesizes evidence from all sources, prioritizing state-dependent rules for g1 and consistent self-toggling for g2/g3. Edge cases and unresolved conflicts are explicitly noted.