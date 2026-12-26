---
name: state-prediction-p03-h16
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Observations**: No clicks on g1 buttons (B, H, I) are recorded in the trajectory.  
**Inference**: No evidence is available to determine the transition rule for g1. The rule remains **undetermined** based on the provided data.

---

## Glyph g2
**Observations**:  
- Clicked cell **C** (value 0) flips to 1.  
- No neighboring cells change.  

**Rule**:  
When a **g2** cell is clicked:  
- **If the cell is 0**, it flips to 1.  
- **If the cell is 1**, it flips to 0.  
- **No neighboring cells are affected**.  

**Supporting Evidence**:  
- Trajectory H16, Step 1: Clicking **C** (g2, 0 → 1) results in only **C** changing.  

---

## Glyph g3
**Observations**:  
- Clicked cell **G** (value 1) flips to 0.  
- Clicked cell **E** (value 1) flips to 0.  
- Clicked cell **D** (value 0) flips to 1.  
- No neighboring cells change.  

**Rule**:  
When a **g3** cell is clicked:  
- **Flip the clicked cell** (0 → 1 or 1 → 0).  
- **No neighboring cells are affected**.  

**Supporting Evidence**:  
- Trajectory H16, Steps 2–4: Clicking **G**, **E**, and **D** (all g3) results in only the clicked cell flipping.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the clicked cell** (0 → 1 or 1 → 0) for **g2** or **g3**.  
4. **Ignore neighbors**; they remain unchanged.  
5. **For g1**, no rule is defined based on the provided data.  

**Unresolved Cases**:  
- The effect of clicking **g1** is not observed in the trajectory.  
- No evidence of neighbor interactions for **g2** or **g3** (all changes are isolated to the clicked cell).  

**Trajectory IDs Cited**: H16 (Steps 1–4).
