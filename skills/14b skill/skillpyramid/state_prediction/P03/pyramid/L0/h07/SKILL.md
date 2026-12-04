---
name: state-prediction-p03-h07
description: |
  Skill for Instance P03
---

### Skill for Instance P03

#### Glyph g1
**Rule**: When a g1 cell is clicked, if the cell's value is **1**, flip the cell itself, its **right neighbor**, and the cell **directly below** it. If the cell's value is **0**, flip only the cell itself.  
**Evidence**:  
- **Step 1**: Clicking H (g1, value 1) flipped H (from 1→0) and I (from 0→1), and E (from 0→1) in a later step (Step 3) when clicking B (g1, value 1).  
- **Step 2**: Clicking H (g1, value 0) flipped only H (from 0→1).  
- **Step 3**: Clicking B (g1, value 1) flipped B (from 1→0), C (from 0→1), and E (from 0→1).  
**Application**: For any g1 cell, check its value before the click. If 1, flip the cell, its right neighbor (if exists), and the cell directly below (if exists). If 0, flip only the cell itself.  

---

#### Glyph g3  
**Rule**: When a g3 cell is clicked, **flip the cell itself** regardless of its original value.  
**Evidence**:  
- **Step 5**: Clicking E (g3, value 1) flipped E (from 1→0).  
- **Step 6**: Clicking D (g3, value 1) flipped D (from 1→0).  
- **Step 7**: Clicking E (g3, value 0) flipped E (from 0→1).  
**Application**: For any g3 cell, flip the cell itself. Neighboring cells remain unchanged.  

---

#### Glyph g2  
**Rule**: When a g2 cell is clicked, **flip the cell itself** if its original value is **1**. The effect of clicking a g2 cell with value **0** is **uncertain** due to insufficient data.  
**Evidence**:  
- **Step 8**: Clicking A (g2, value 1) flipped A (from 1→0).  
**Application**: For a g2 cell with value 1, flip the cell itself. For a g2 cell with value 0, no changes are observed in this trajectory, but this does not confirm the rule (e.g., it may flip or remain unchanged). Further data is needed to resolve this ambiguity.  

---

### Notes on Uncertainty
- **g2** lacks sufficient observations to determine the rule for value 0. The rule for 1 is inferred from a single step.  
- **g1**'s rule is supported by multiple steps, but the "right neighbor" and "below" logic must be clipped at board boundaries.  
- Rules apply independently of the goal and remaining clicks.
