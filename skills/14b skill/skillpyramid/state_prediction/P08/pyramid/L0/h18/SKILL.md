---
name: state-prediction-p08-h18
description: |
  Transition Rules for Glyphs in Instance P08
---

# Transition Rules for Glyphs in Instance P08

## Glyph g1
**Evidence**:  
- Clicking **E** (g1, value 0) flipped E (self) and **H** (down neighbor).  
- Clicking **I** (g1, value 0) flipped only I (no down neighbor exists).  
- Clicking **B** (g1, value 1) flipped only B.  

**Rule**:  
When a **g1** cell is clicked:  
- If the cell is **0**, flip **itself** and its **down neighbor** (if within bounds).  
- If the cell is **1**, flip **only itself**.  

**Application**:  
Identify the clicked cell's value. If 0, flip the cell and its down neighbor (if valid). If 1, flip only the cell.  

---

## Glyph g2
**Evidence**:  
- Clicking **D** (g2, value 1) flipped only D.  
- Clicking **A** (g2, value 0) flipped only A.  

**Rule**:  
When a **g2** cell is clicked, **always flip only itself**, regardless of its original value.  

**Application**:  
Clicking any **g2** cell toggles its value (0→1 or 1→0) without affecting neighbors.  

---

## Glyph g3
**Evidence**:  
- Clicking **F** (g3, value 1) flipped only F (right neighbor out of bounds).  
- Clicking **H** (g3, value 1) flipped H (self) and **I** (right neighbor).  

**Rule**:  
When a **g3** cell is clicked and its value is **1**, flip **itself** and its **right neighbor** (if within bounds).  

**Unresolved Case**:  
No observations exist for **g3** clicked on **0**. The rule for this scenario remains undetermined.  

**Application**:  
If a **g3** cell is **1**, flip itself and its right neighbor (if valid). If the cell is **0**, the effect is unknown based on this trajectory.  

---

**Summary**:  
- **g1** and **g3** rules depend on the clicked cell's value.  
- **g2** toggles only itself.  
- **g3**'s behavior for **0** requires further data.
