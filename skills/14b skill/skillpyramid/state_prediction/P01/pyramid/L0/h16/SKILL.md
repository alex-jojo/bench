---
name: state-prediction-p01-h16
description: |
  State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## **g1 Rule**
**Evidence:**  
- Clicking A (g1) when it was 1 (trajectory H16, step 4) flipped A from 1 → 0.  
- Clicking A (g1) when it was 0 (trajectory H16, step 6) flipped A from 0 → 1.  
- Clicking C (g3) when it was 0 (step 5) flipped C, but this is for g3, not g1.  

**Rule:**  
When a cell with glyph **g1** is clicked, it **flips itself** (0 ↔ 1) **regardless of its original value**. No neighboring cells are affected.  

**Application:**  
- Clicking any g1 cell toggles its value.  
- **No uncertainty** in this rule based on observed data.  

---

## **g2 Rule**  
**Evidence:**  
- Clicking E (g2) when it was 1 (step 2) flipped E (1 → 0) and its right neighbor F (0 → 1).  
- Clicking F (g2) when it was 1 (step 3) flipped F (1 → 0) but had **no effect on its right neighbor** (out of bounds).  

**Rule:**  
When a cell with glyph **g2** is clicked:  
- If the cell was **1** before the click:  
  - **Flip the clicked cell** (1 → 0).  
  - **Flip the right neighbor** (if it exists, i.e., column < 3 in a 3-column grid).  
- If the cell was **0** before the click:  
  - **Uncertain** (no observed data in this trajectory).  

**Application:**  
- Click a g2 cell:  
  - If it is 1, flip itself and its right neighbor (if in bounds).  
  - If it is 0, **behavior is unknown** (requires further testing).  

---

## **g3 Rule**  
**Evidence:**  
- Clicking D (g3) when it was 0 (step 1) flipped D (0 → 1).  
- Clicking C (g3) when it was 0 (step 5) flipped C (0 → 1).  

**Rule:**  
When a cell with glyph **g3** is clicked:  
- If the cell was **0** before the click:  
  - **Flip the clicked cell** (0 → 1).  
- If the cell was **1** before the click:  
  - **Uncertain** (no observed data in this trajectory).  

**Application:**  
- Click a g3 cell:  
  - If it is 0, flip itself.  
  - If it is 1, **behavior is unknown** (requires further testing).  

---

## **Unresolved Cases**  
- **g2 on 0**: No data in this trajectory.  
- **g3 on 1**: No data in this trajectory.  
- **Chained effects**: Rules apply **simultaneously** using original values; no chained clicks are triggered.  

**Note:** These rules are derived from the observed trajectory H16 and may not generalize without further testing.
