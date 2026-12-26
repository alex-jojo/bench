---
name: state-prediction-p12-h14
description: |
  Skill for Instance P12 using atomic cell-value-flip operation
---

# Skill for Instance P12

## Glyph g1
**Evidence**: Clicked on F (1→0) and I (1→0).  
- When a **g1** cell is **1** before the click:  
  - [reuse skill: cell-value-flip | when: any click | provides: toggled cell value]  
  - The **down neighbor** (if exists) flips:  
    - If the **neighbor was 0**, it becomes **1** (observed in F→I).  
    - If the **neighbor is out-of-bounds**, no change (observed in I).  
- **Unconfirmed**: Behavior when clicked cell is **0** (no examples in the trajectory).  

**Application**:  
For a **g1** click:  
1. [reuse skill: cell-value-flip | when: any click | provides: toggled cell value]  
2. Check the **down neighbor** (row+1, same column). If within bounds, flip its value based on the original values:  
   - (clicked=1, neighbor=0) → neighbor becomes **1**.  
   - (clicked=1, neighbor=1) → neighbor becomes **0**.  

---

## Glyph g3
**Evidence**: Clicked on G (1→0), H (1→0), and C (1→0).  
- When a **g3** cell is **1** before the click:  
  - [reuse skill: cell-value-flip | when: any click | provides: toggled cell value]  
  - **No neighbors are affected** (observed in all cases).  
- **Unconfirmed**: Behavior when clicked cell is **0** (no examples in the trajectory).  

**Application**:  
For a **g3** click:  
1. [reuse skill: cell-value-flip | when: any click | provides: toggled cell value]  
2. **No changes** to neighbors (regardless of their original values).  

---

## Glyph g2
**Evidence**: No clicks on g2 cells (A, D, E) in the trajectory.  
- **Unresolved**: Rules for **g2** are **undetermined** from this data.  

**Application**:  
- **Unknown**. Cannot infer behavior for g2 from this trajectory.  

---

### Summary
- **g1**: Triggers [reuse skill: cell-value-flip] and affects down neighbor based on original values.  
- **g3**: Triggers [reuse skill: cell-value-flip] with no neighbor changes.  
- **g2**: Rules not observed in this trajectory.  

**Trajectory H14** confirms these rules for g1 and g3.
