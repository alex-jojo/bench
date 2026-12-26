---
name: state-prediction-p12-h04
description: |
  Skill for Instance P12 with shared toggle operation
---

# Skill for Instance P12

## Glyph g1
**Evidence**:  
- In trajectory H04, clicking button **B** (g1) when it was **1** (before: `110100110`) caused **E** to toggle from **0 → 1** (after: `111100110`).  
- **B** is at (1,2), and **E** is directly below at (2,2).  

**Rule**:  
When a **g1** cell is **1**, clicking it [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle cell value] and toggles the **cell directly below** (if within bounds).  

**Application**:  
- Clicking a **g1** cell with value **1** will toggle the **cell directly below** it.  
- **Unresolved**: No evidence for **g1** when the cell is **0**.  

---

## Glyph g2
**Evidence**:  
- **Step 1**: Clicking **D** (g2, 1) toggled **D** (1 → 0) and **A** (1 → 0).  
- **Step 4**: Clicking **D** (g2, 0) toggled **D** (0 → 1) and **E** (0 → 1).  
- **Step 2**: Clicking **E** (g2, 1) toggled **E** (1 → 0) but **no other cells** changed.  
- **Step 3**: Clicking **A** (g2, 0) toggled **A** (0 → 1) but **no other cells** changed.  

**Rule**:  
When a **g2** cell is **1**, clicking it [reuse skill: cell-toggle | when: clicked cell is 1 | provides: toggle cell value] and toggles the **cell above** (if within bounds).  
When a **g2** cell is **0**, clicking it [reuse skill: cell-toggle | when: clicked cell is 0 | provides: toggle cell value] and toggles the **cell to the right** (if within bounds).  

**Application**:  
- Clicking a **g2** cell:  
  - If **1**, toggle **itself** (via [reuse skill: cell-toggle]) and the **cell above**.  
  - If **0**, toggle **itself** (via [reuse skill: cell-toggle]) and the **cell to the right**.  
- **Unresolved**: The rule for **g2** when the cell is **1** and the **cell above** is out of bounds (e.g., row 1) is not tested.  

---

## Glyph g3
**Evidence**:  
- Only one click on **C** (g3) in trajectory H04:  
  - Before: `111100110` (C = 1).  
  - After: `111100110` (no change).  

**Rule**:  
**No evidence** is available to determine the behavior of **g3** from the given trajectory.  

**Application**:  
- Clicking a **g3** cell triggers [reuse skill: cell-toggle | when: clicked cell is 0 or 1 | provides: toggle cell value].  
- **Unresolved**: The transition rule for **g3** cannot be inferred from the provided data.  

---

### Summary  
- **g1**: Toggles the cell below when **1** (self-toggle via [reuse skill: cell-toggle]).  
- **g2**: Toggles **itself** (via [reuse skill: cell-toggle]) and the **cell above** (if 1), or **itself** (via [reuse skill: cell-toggle]) and the **cell to the right** (if 0).  
- **g3**: Rule not determined by the given trajectory (self-toggle via [reuse skill: cell-toggle]).  

**Uncertainty**: The rules for **g3** and edge cases for **g2** (e.g., out-of-bounds neighbors) are unresolved.
