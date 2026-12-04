---
name: state-prediction-p12-h12
description: |
  State-Transition Skill for Instance P12 with Reused Cell Toggle
---

# State-Transition Skill for Instance P12

## Glyph g2
**Evidence**:  
- **Step 2**: Clicked E (g2, value 0) → toggled only E (from 0 to 1).  
- **Step 3**: Clicked E (g2, value 1) → toggled E (from 1 to 0), B (from 1 to 0), and D (from 1 to 0).  
- **Step 5**: Clicked A (g2, value 1) → toggled only A (from 1 to 0).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell is **0**, toggle **only itself** via [reuse skill: cell-toggle | when: cell click | provides: base value inversion].  
- If the cell is **1**, toggle **itself**, the **cell above** (if exists), and the **cell to the left** (if exists).  

**Application**:  
For a click on cell (row, col):  
1. Check the cell's value before the click.  
2. If the value is **0**:  
   - Use [reuse skill: cell-toggle | when: cell click | provides: base value inversion] to flip the cell's value.  
3. If the value is **1**:  
   - Use [reuse skill: cell-toggle | when: cell click | provides: base value inversion] to flip the cell's value.  
   - Flip the cell above (row-1, col) if it exists.  
   - Flip the cell to the left (row, col-1) if it exists.  
- Apply all changes simultaneously using the original board state, clipping at board boundaries.  

---

## Glyph g3  
**Evidence**:  
- **Step 1**: Clicked C (g3, value 0) → toggled only C (from 0 to 1).  
- **Step 4**: Clicked G (g3, value 1) → toggled only G (from 1 to 0).  

**Rule**:  
When a **g3** cell is clicked:  
- Toggle **only itself** via [reuse skill: cell-toggle | when: cell click | provides: base value inversion].  

**Application**:  
For any **g3** cell:  
- Use [reuse skill: cell-toggle | when: cell click | provides: base value inversion] to flip the cell's value.  
- No neighbor effects are applied.  

---

## Glyph g1  
**Observation**:  
No clicks on **g1** cells (B, F, I) in the trajectory.  

**Conclusion**:  
**No evidence** is available to determine the transition rule for **g1** in this trajectory.  
**Unresolved Case**: The rule for **g1** remains undetermined.  

---

## Summary  
- **g2** and **g3** rules now delegate self-toggle to [reuse skill: cell-toggle | when: cell click | provides: base value inversion].  
- **g1** requires further observations to define its rule.  
- Rules apply simultaneously using original board states, clipping at boundaries.  
- **Trajectory H12** confirms g2's value-dependent neighbor toggling and g3's self-only toggling via reused atomic operation.
