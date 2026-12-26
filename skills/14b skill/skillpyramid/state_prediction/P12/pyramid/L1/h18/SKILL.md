---
name: state-prediction-p12-h18
description: |
  Skill for Instance P12 with reused cell-value-flip operation
---

# Skill for Instance P12

## Glyph g1
**Rule:** Clicking a g1 cell triggers [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value].  
**Evidence:**  
- In trajectory H18, clicking **B** (g1, value 0) changed it to 1 (step 4).  
- Clicking **F** (g1, value 1) changed it to 0 (step 5).  
**Application:** Toggle the clicked cell's value using the atomic flip operation. No neighbor changes observed.  

---

## Glyph g2
**Rule:** Clicking a g2 cell triggers [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value].  
**Evidence:**  
- Clicking **A** (g2, value 0) flipped it to 1 (step 3).  
- Clicking **E** (g2, value 0) flipped it to 1 (step 6).  
**Unresolved Case:** No examples of clicking a g2 cell with value 1.  
**Application:** Flip the clicked cell using the atomic operation (0↔1). Note: Original data only observed flips from 0→1.  

---

## Glyph g3
**Rule:** Clicking a g3 cell triggers [reuse skill: cell-value-flip | when: any click | provides: toggle clicked cell value].  
**Evidence:**  
- Clicking **G** (g3, value 0) flipped it to 1 (step 1).  
- Clicking **C** (g3, value 0) flipped it to 1 (step 2).  
**Unresolved Case:** No examples of clicking a g3 cell with value 1.  
**Application:** Flip the clicked cell using the atomic operation (0↔1). Note: Original data only observed flips from 0→1.  

---

**Notes:**  
- All transitions observed in this trajectory only affect the **clicked cell**. No neighbor changes were triggered.  
- Rules for g2 and g3 now use the universal [cell-value-flip] operation, which toggles 0↔1 regardless of pre-click state.  
- Original data lacked examples of g2/g3 cells with value 1, but the atomic operation assumes flipping is valid for all states.  
- Rules apply **independently of the goal** and remaining clicks.
