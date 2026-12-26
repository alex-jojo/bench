---
name: state-prediction-p04-h18
description: |
  Skill for Instance P04: State-Transition Rules for Glyphs
---

# Skill for Instance P04: State-Transition Rules for Glyphs

## Glyph g1
**Rule**: Clicking a cell with glyph `g1` flips the **clicked cell only**, regardless of its original value (0 or 1).  
**Evidence**:  
- Step 3: Clicking **G** (g1, value 1) flipped **G** (from 1 → 0).  
- Step 5: Clicking **D** (g1, value 0) flipped **D** (from 0 → 1).  
**Application**: When a `g1` cell is clicked, flip the cell itself. Neighbors remain unchanged.  

---

## Glyph g2
**Rule**: Clicking a cell with glyph `g2` **flips the clicked cell and its right neighbor** if the clicked cell was **0** before the click. If the clicked cell was **1**, the rule is **not observed** in the provided data.  
**Evidence**:  
- Step 2: Clicking **H** (g2, value 0) flipped **H** (from 0 → 1) and its right neighbor **I** (from 1 → 0).  
**Application**: When a `g2` cell is clicked and its original value is **0**, flip the clicked cell and its right neighbor. If the right neighbor is out of bounds (e.g., column 3), only the clicked cell flips.  

---

## Glyph g3
**Rule**: Clicking a cell with glyph `g3` behaves differently based on its original value:  
- If the clicked cell was **0**, it flips **the clicked cell and its left neighbor**.  
- If the clicked cell was **1**, it flips **only the clicked cell**.  
**Evidence**:  
- Step 1: Clicking **E** (g3, value 0) flipped **E** (from 0 → 1) and its left neighbor **D** (from 1 → 0).  
- Step 4: Clicking **A** (g3, value 1) flipped **A** (from 1 → 0). No left neighbor exists for **A**, so only the clicked cell flipped.  
**Application**: When a `g3` cell is clicked:  
- If the original value is **0**, flip the clicked cell and its left neighbor (if within bounds).  
- If the original value is **1**, flip the clicked cell only.  

---

## Unresolved Cases
- **g2 on value 1**: No observations in the trajectory test this scenario. The rule for `g2` when clicked on **1** is **unknown** based on the provided data.  
- **g3 on value 1 with neighbors**: The rule for `g3` when clicked on **1** is confirmed, but no evidence exists for whether neighbors might be affected in other contexts.  

This skill applies to all boards with the same glyph rules, assuming the environment adheres to the observed patterns.
