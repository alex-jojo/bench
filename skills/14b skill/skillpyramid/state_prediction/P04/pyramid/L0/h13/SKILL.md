---
name: state-prediction-p04-h13
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Rule:** Clicking a g1 cell flips the clicked cell's value (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking G (g1, value 0) in step 3 flipped it to 1.  
- Clicking I (g1, value 1) in step 7 flipped it to 0.  
**Application:** When a g1 cell is clicked, its value is toggled independently of neighbors.  

---

## Glyph g2
**Rule:** Clicking a g2 cell flips the clicked cell's value. No neighbors are affected.  
**Evidence:**  
- Clicking F (g2, value 1) in step 2 flipped it to 0.  
- Clicking F (g2, value 0) in step 6 flipped it to 1.  
**Application:** When a g2 cell is clicked, its value is toggled independently of neighbors.  

---

## Glyph g3
**Rule:** Clicking a g3 cell flips the clicked cell's value and its left neighbor (if within bounds).  
**Evidence:**  
- Clicking E (g3, value 1) in step 1 flipped E (1→0) and its left neighbor D (1→0).  
- Clicking C (g3, value 0) in step 5 flipped C (0→1) and its left neighbor B (0→1).  
- Clicking A (g3, value 0) in step 4 flipped A (0→1) with no left neighbor (boundary).  
**Application:** When a g3 cell is clicked, flip the clicked cell and its left neighbor (if the neighbor exists).  

---

**Unresolved Cases:**  
- No evidence contradicts the rules for g1, g2, or g3 in this trajectory.  
- The rules are derived from observed transitions and are consistent with all steps.  
- No chained effects or boundary interactions beyond clipping are observed.  

**Application Procedure for New Boards:**  
1. Identify the glyph of the clicked cell.  
2. For g1 or g2: Toggle the clicked cell's value.  
3. For g3: Toggle the clicked cell and its left neighbor (if in bounds).  
4. Apply changes simultaneously using the original board state.
