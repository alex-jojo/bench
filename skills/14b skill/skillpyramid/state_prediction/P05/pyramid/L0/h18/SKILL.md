---
name: state-prediction-p05-h18
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1 Rules
**Evidence:**
- Clicking B (g1, value 0) flipped itself (B) and its down neighbor (E).  
  *Before:* B=0, E=0 → *After:* B=1, E=1.  
- Clicking F (g1, value 1) flipped itself (F) and its down-right neighbor (I).  
  *Before:* F=1, I=0 → *After:* F=0, I=1.  

**Application:**
- When clicking a g1 cell:  
  - If the clicked cell is **0**, flip itself and the **down** neighbor.  
  - If the clicked cell is **1**, flip itself and the **down-right** neighbor.  
  - Clip at board boundaries (no effect if neighbor is out of bounds).  

**Uncertainty:**  
No other g1 clicks observed to confirm consistency.

---

## Glyph g2 Rules
**Evidence:**
- Clicking G (g2, value 0) flipped itself (G).  
  *Before:* G=0 → *After:* G=1.  
- Clicking A (g2, value 0) flipped itself (A).  
  *Before:* A=0 → *After:* A=1.  
- Clicking G (g2, value 0) again did **not** flip itself.  
  *Before:* G=0 → *After:* G=0.  

**Application:**
- When clicking a g2 cell:  
  - If the clicked cell is **0**, flip itself **once** (but evidence is conflicting: sometimes flips, sometimes not).  
  - If the clicked cell is **1**, **no observed effect** (no data).  

**Uncertainty:**  
Inconsistent behavior for g2 when clicked with value 0. The step where G=0 was clicked twice (once flipped, once not) suggests either a data error or a conditional rule not observed.

---

## Glyph g3 Rules
**Evidence:**
- Clicking E (g3, value 1) flipped itself (E) and its **right** neighbor (F).  
  *Before:* E=1, F=0 → *After:* E=0, F=1.  
- Clicking I (g3, value 0) had **no effect** on itself or neighbors.  

**Application:**
- When clicking a g3 cell:  
  - If the clicked cell is **1**, flip itself and the **right** neighbor.  
  - If the clicked cell is **0**, no changes occur.  

**Uncertainty:**  
No data for g3 when clicked with value 1 beyond the first example.

---

## Summary
- **g1** has clear conditional rules based on its value.  
- **g2** shows inconsistent behavior for value 0; further data needed.  
- **g3** only acts when its value is 1, flipping itself and the right neighbor.  

**Trajectory IDs Cited:** H18 (steps 1, 2, 3, 5, 6, 7).
