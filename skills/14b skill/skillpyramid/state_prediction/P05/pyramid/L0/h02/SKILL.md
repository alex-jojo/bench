---
name: state-prediction-p05-h02
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1
**Rule**: Clicking a g1 cell flips the clicked cell itself.  
**Evidence**:  
- Trajectory H02, step 3: Clicking B (g1, original value 1) changed it to 0. No other cells changed.  
**Application**:  
- When a g1 cell is clicked, its value flips (0→1 or 1→0). Neighbors remain unchanged.  
**Unresolved Cases**:  
- No observations for g1 clicked on 0. The rule may differ for 0, but evidence is insufficient to confirm.

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the clicked cell itself.  
**Evidence**:  
- Trajectory H02, step 2: Clicking C (g2, original value 1) changed it to 0. No other cells changed.  
**Application**:  
- When a g2 cell is clicked, its value flips (0→1 or 1→0). Neighbors remain unchanged.  
**Unresolved Cases**:  
- No observations for g2 clicked on 0. The rule may differ for 0, but evidence is insufficient to confirm.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the clicked cell and its right neighbor (if within bounds).  
**Evidence**:  
- Trajectory H02, step 1: Clicking I (g3, original value 0) flipped I to 1 (no right neighbor).  
- Trajectory H02, step 4: Clicking D (g3, original value 1) flipped D and its right neighbor E (from 1→0).  
- Trajectory H02, step 5: Clicking E (g3, original value 0) flipped E and its right neighbor F (from 0→1).  
**Application**:  
- When a g3 cell is clicked, it and its right neighbor (if within bounds) are flipped (0→1 or 1→0).  
**Unresolved Cases**:  
- No observations for g3 clicked on 0 with a right neighbor that is 1, or for g3 clicked on 1 with a right neighbor that is 0. The rule applies universally based on the observed pattern.  

---

**Summary**:  
- g1 and g2 only flip the clicked cell itself (based on limited evidence).  
- g3 flips the clicked cell and its right neighbor (if exists).  
- Further observations are needed to confirm rules for g1 and g2 when clicked on 0.
