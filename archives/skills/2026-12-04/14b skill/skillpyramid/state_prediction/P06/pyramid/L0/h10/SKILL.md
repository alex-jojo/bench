---
name: state-prediction-p06-h10
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1
**Rule**:  
- When a **g1** cell is **0**, clicking it toggles **only itself**.  
- When a **g1** cell is **1**, clicking it toggles **itself**, the **cell to the right**, and the **cell below** (if within bounds).  

**Supporting Evidence**:  
- **Step 3**: Clicking **E (g1, 1)** toggled **E**, **F (right)**, and **H (below)**.  
- **Step 5**: Clicking **I (g1, 0)** toggled **only I**.  
- **Step 6**: Clicking **G (g1, 1)** toggled **G** and **H (right)** (no cell below G).  

**Application Procedure**:  
1. Identify the clicked **g1** cell’s value (0 or 1).  
2. If **0**, toggle only the clicked cell.  
3. If **1**, toggle the clicked cell, its right neighbor, and its bottom neighbor (if within bounds).  

---

## Glyph g2  
**Rule**:  
- When a **g2** cell is **0**, clicking it toggles **only itself**.  
- When a **g2** cell is **1**, clicking it toggles **itself**, the **cell above**, and the **cell to the left** (if within bounds).  

**Supporting Evidence**:  
- **Step 1**: Clicking **A (g2, 0)** toggled **only A**.  
- **Step 2**: Clicking **H (g2, 1)** toggled **H**, **E (above)**, and **G (left)**.  

**Application Procedure**:  
1. Identify the clicked **g2** cell’s value (0 or 1).  
2. If **0**, toggle only the clicked cell.  
3. If **1**, toggle the clicked cell, its top neighbor, and its left neighbor (if within bounds).  

---

## Glyph g3  
**Rule**:  
- When a **g3** cell is **1**, clicking it toggles **only itself**.  
- **Unresolved**: No observations for **g3** when it is **0**.  

**Supporting Evidence**:  
- **Step 4**: Clicking **B (g3, 1)** toggled **only B**.  

**Application Procedure**:  
1. If the clicked **g3** cell is **1**, toggle only itself.  
2. **Unresolved**: Behavior for **g3** when it is **0** is unknown (no observed data).  

---

### Notes  
- Rules apply **independently** of the goal and remaining clicks.  
- Changes are applied **simultaneously** using the original board state.  
- **Unresolved Cases**: The behavior of **g3** when it is **0** requires further observation.
