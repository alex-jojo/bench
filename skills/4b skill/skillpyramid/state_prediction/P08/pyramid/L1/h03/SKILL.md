---
name: state-prediction-p08-h03
description: |
  Skill Output
---

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

**Rules for g1:**
- **Action:** Click a cell with glyph `g1`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** [reuse skill: cell-flip-atomic | when: clicked cell is g1, g2, or g3 | provides: flip cell value].  
**Evidence:**  
- Clicking `I` (g1, value 1) flips to 0 (step 7).  
- Clicking `C` (g2, value 0) flips to 1 (step 5).  
- Clicking `D` (g1, value 0) flips to 1 (step 6).  

**Rules for g2:**
- **Action:** Click a cell with glyph `g2`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** [reuse skill: cell-flip-atomic | when: clicked cell is g1, g2, or g3 | provides: flip cell value].  
**Evidence:**  
- Clicking `G` (g2, value 1) flips to 0 (step 2).  
- Clicking `C` (g2, value 0) flips to 1 (step 5).  

**Rules for g3:**
- **Action:** Click a cell with glyph `g3`.
- **Condition:** The clicked cell is `0` or `1`.
- **Effect:** [reuse skill: cell-flip-atomic | when: clicked cell is g1, g2, or g3 | provides: flip cell value].  
**Evidence:**  
- Clicking `F` (g3, value 1) flips to 0 (step 1).  
- Clicking `A` (g3, value 1) flips to 0 (step 3).  

---

**Application Procedure:**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. [reuse skill: cell-flip-atomic | when: clicked cell is g1, g2, or g3 | provides: flip cell value].  
4. **No neighbors are affected** unless additional rules (not observed in this trajectory) apply.  

**Unresolved Cases:**  
- The rules do not account for neighbor interactions, as no changes to neighbors were observed in the trajectory.  
- The rules assume that only the clicked cell is updated, which may not hold in other scenarios not tested here.  

**Citation:**  
- Trajectory ID: `H03`  
- Observations: All clicks in the trajectory resulted in the clicked cell flipping, with no changes to neighbors.
