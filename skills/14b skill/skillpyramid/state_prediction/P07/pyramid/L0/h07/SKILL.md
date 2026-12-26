---
name: state-prediction-p07-h07
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1  
**Evidence**:  
- Clicking **I** (g1, value 0) flipped **I** to 1.  
- Clicking **G** (g1, value 0) flipped **G** to 1.  

**Rule**:  
When a **g1** cell is clicked:  
- If the clicked cell is **0**, it **flips to 1**.  
- If the clicked cell is **1**, the behavior is **untested** (no observations).  

**Application**:  
- Check the clicked cell’s value.  
- If **0**, flip it.  
- Ignore neighbors.  

---

## Glyph g2  
**Evidence**:  
- Clicking **F** (g2, value 0) flipped **F** to 1.  

**Rule**:  
When a **g2** cell is clicked:  
- If the clicked cell is **0**, it **flips to 1**.  
- If the clicked cell is **1**, the behavior is **untested** (no observations).  

**Application**:  
- Check the clicked cell’s value.  
- If **0**, flip it.  
- Ignore neighbors.  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 1) flipped **B** to 0 and **A** (left neighbor) to 1.  
- Clicking **E** (g3, value 0) flipped **E** to 1 and **D** (left neighbor) to 1.  

**Rule**:  
When a **g3** cell is clicked:  
- **Always flip the clicked cell**.  
- **Always flip its left neighbor** (if it exists).  

**Application**:  
- Check the clicked cell’s value and its left neighbor (if any).  
- Flip both the clicked cell and its left neighbor **regardless of their original values**.  
- If the clicked cell is in the **leftmost column**, only flip the clicked cell.  

---

## Unresolved Cases  
- **g1** and **g2** rules for **clicked value 1** are **untested**.  
- **g3** behavior for other stencils (e.g., up/down/right) is **not observed**.  

**Trajectory Cited**: H07 (steps 1–5).
