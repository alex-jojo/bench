---
name: state-prediction-p11-h04
description: |
  State Transition Rules for Glyphs g1, g2, and g3 with Shared Toggle Operation
---

# Skill: State Transition Rules for Glyphs g1, g2, and g3

## Glyph g1  
**Rule**: When clicked on a **0**, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] and flip the cell **directly below** it (if within board boundaries).  
**Evidence**:  
- Trajectory H04, step 3: Clicking **F (g1)** (value 0) flipped **F** (position 6) to 1 and **I** (position 9, directly below F) to 1.  
- Trajectory H04, step 5: Clicking **G (g1)** (value 0) flipped **G** (position 7) to 1, with no cell below (boundary clip).  

**Uncertainty**: No observations for g1 clicked on **1**. The rule for this case is untested.

---

## Glyph g2  
**Rule**: When clicked on a **1**, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] only.  
**Evidence**:  
- Trajectory H04, step 1: Clicking **E (g2)** (value 1) flipped **E** (position 5) to 0, with no other changes.  

**Uncertainty**: No observations for g2 clicked on **0**. The rule for this case is untested.

---

## Glyph g3  
**Rule**: When clicked on a **0**, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] and flip the cell **to the right** (if within board boundaries). When clicked on a **1**, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] only.  
**Evidence**:  
- Trajectory H04, step 2: Clicking **H (g3)** (value 0) flipped **H** (position 8) to 1 and **I** (position 9, to the right) to 0.  
- Trajectory H04, step 4: Clicking **I (g3)** (value 1) flipped **I** (position 9) to 0, with no other changes.  

**Boundary Handling**:  
- Right edge cells (e.g., I) have no right neighbor; only the clicked cell is flipped.  

---

## Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell’s value before the click (0 or 1).  
3. Apply the glyph-specific rule:  
   - **g1**: If 0, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] and flip cell below (if exists).  
   - **g2**: If 1, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] only.  
   - **g3**: If 0, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] and flip right neighbor (if exists); if 1, [reuse skill: cell-toggle-self | when: self-toggle | provides: flip clicked cell] only.  
4. Clip changes at board boundaries (no out-of-bounds updates).  
5. Apply all changes simultaneously using the original board state.  

**Note**: Rules for untested cases (e.g., g1 on 1, g2 on 0) are unknown and should not be assumed.
