---
name: state-prediction-p06-h08
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  

**g2**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  

**g3**  
- **Rules not determined from the provided trajectory.**  
  - No explicit steps in the recorded attempts involve clicking a g3 cell.  
  - The initial state includes g3 cells (B, D, F), but their behavior is not observed in the trajectory.  
  - **Uncertainty**: The rules for g3 cannot be inferred from the given data.  

---

#### **Application Procedure**

1. **For g1**:  
   - Click a cell with glyph g1.  
   - If the cell is **1**, flip it to **0** and flip the **right** and **down** neighbors.  
   - If the cell is **0**, flip it to **1** and flip the **right** and **down** neighbors.  

2. **For g2**:  
   - Click a cell with glyph g2.  
   - If the cell is **1**, flip it to **0** and flip the **left** neighbor.  
   - If the cell is **0**, flip it to **1** and flip the **left** neighbor.  

3. **For g3**:  
   - **No rules can be determined** from the provided trajectory.  
   - Further observations or steps involving g3 are required to infer its behavior.  

---

#### **Supporting Evidence**

- **g1**: Confirmed through steps involving E (g1) and G (g1).  
  - Clicking E (1) flipped E to 0 and affected F (right) and H (down).  
  - Clicking G (0) flipped G to 1 and affected H (right).  
- **g2**: Confirmed through steps involving C (g2) and A (g2).  
  - Clicking C (1) flipped C to 0 and affected B (left).  
  - Clicking A (0) flipped A to 1 (no left neighbor).  
- **g3**: No steps in the trajectory involve g3, so no evidence.  

---

#### **Unresolved Cases**

- The rules for **g3** cannot be determined from the provided trajectory.  
- The environment may have different rules for g3 that are not observable in the given steps.  
- Further experimental clicks on g3 cells are required to infer its behavior.
