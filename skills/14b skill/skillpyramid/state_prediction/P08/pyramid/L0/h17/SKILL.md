---
name: state-prediction-p08-h17
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Evidence**:  
- **Trajectory H17, Step 4**: Clicking **B** (glyph g1) when its value was **0** caused **B**, **E**, and **H** to flip from **0→1**.  
- **Observation**: The clicked cell (B) and all cells directly below it in the same column (E, H) changed.  

**Rule**:  
When **g1** is clicked on a **0**, the **clicked cell** and **all cells below it in the same column** flip (0→1 or 1→0).  

**Application**:  
- Identify the clicked cell's column.  
- Flip the clicked cell and every cell below it in the column.  
- **Uncertainty**: No evidence for when **g1** is clicked on **1**.  

---

## Glyph g2
**Evidence**:  
- **Trajectory H17, Steps 1 and 3**: Clicking **D** (glyph g2) toggled its value from **1→0** (Step 1) and **0→1** (Step 3).  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g2** is clicked, the **clicked cell** flips (0→1 or 1→0). Neighbors are unaffected.  

**Application**:  
- Flip the clicked cell alone.  
- **Uncertainty**: No evidence for interactions with other glyphs or edge cases.  

---

## Glyph g3
**Evidence**:  
- **Trajectory H17, Step 2**: Clicking **A** (glyph g3) when its value was **0** caused **A** to flip from **0→1**.  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g3** is clicked on a **0**, the **clicked cell** flips (0→1).  

**Application**:  
- Flip the clicked cell only.  
- **Uncertainty**: No evidence for when **g3** is clicked on **1**.  

---

### Notes on Unresolved Cases
- **g1** and **g3** rules are only confirmed for **0**-valued clicks. Their behavior on **1**-valued clicks is untested in this trajectory.  
- **g2** has consistent behavior across all observed clicks.  
- All changes are applied simultaneously using the original board state.
