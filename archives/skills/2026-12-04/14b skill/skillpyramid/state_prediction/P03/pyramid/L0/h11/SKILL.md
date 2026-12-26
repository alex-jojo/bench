---
name: state-prediction-p03-h11
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1 Transition Rules
**Evidence**:  
- Clicking **B** (g1, value 0) toggled only **B** (step 2).  
- Clicking **B** (g1, value 1) toggled **B**, **A**, and **C** (step 3).  

**Rule**:  
When a **g1** cell is clicked:  
- If the cell was **0**, toggle **only itself**.  
- If the cell was **1**, toggle **itself and its immediate left/right neighbors** (if within bounds).  

**Application**:  
For a clicked **g1** cell:  
1. Check its value (0 or 1) before the click.  
2. If **0**, flip the cell’s value.  
3. If **1**, flip the cell’s value and its left/right neighbors (ignore out-of-bound cells).  

**Unresolved**: No evidence for **g1** when clicked on **0** with neighbors (only tested on edge cases).  

---

## Glyph g2 Transition Rules  
**Evidence**:  
- Clicking **C** (g2, value 1) toggled **C** and its **left neighbor B** (step 4).  

**Rule**:  
When a **g2** cell is clicked:  
- If the cell was **1**, toggle **itself and its immediate left neighbor** (if within bounds).  

**Application**:  
For a clicked **g2** cell:  
1. Check its value (0 or 1) before the click.  
2. If **1**, flip the cell’s value and its left neighbor (ignore out-of-bound cells).  

**Unresolved**: No evidence for **g2** when clicked on **0**.  

---

## Glyph g3 Transition Rules  
**Evidence**:  
- Clicking **E** (g3, value 0) toggled only **E** (step 1).  

**Rule**:  
When a **g3** cell is clicked:  
- If the cell was **0**, toggle **only itself**.  

**Application**:  
For a clicked **g3** cell:  
1. Check its value (0 or 1) before the click.  
2. If **0**, flip the cell’s value.  

**Unresolved**: No evidence for **g3** when clicked on **1**.  

---

## Summary of Uncertainty  
- **g1**: Confirmed rules for 0 and 1; no edge-case neighbor conflicts observed.  
- **g2**: Only tested on **1**; behavior for **0** is unknown.  
- **g3**: Only tested on **0**; behavior for **1** is unknown.  

**Note**: Rules apply to all boards and goals, but unresolved cases require further testing.
