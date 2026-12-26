---
name: state-prediction-p06-h16
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1 Rules
**Observation:** Clicking a g1 cell on value 1 flips the cell itself, its right neighbor (if exists), and its down neighbor (if exists). Clicking a g1 cell on value 0 flips the cell itself and its right neighbor (if exists).  
**Supporting Evidence:**  
- Step 2 (click E): g1 (value 1) flipped self (E), right (F), and down (H).  
- Step 4 (click G): g1 (value 1) flipped self (G) and right (H).  
- Step 7 (click G): g1 (value 0) flipped self (G) and right (H).  

**Application:** When clicking a g1 cell, check its original value. If 1, flip self, right (if exists), and down (if exists). If 0, flip self and right (if exists).  

---

## Glyph g2 Rules  
**Observation:** Clicking a g2 cell on value 1 flips the cell itself and its left neighbor (if exists).  
**Supporting Evidence:**  
- Step 1 (click C): g2 (value 1) flipped self (C) and left (B).  
- Step 5 (click A): g2 (value 1) flipped self (A) only (no left neighbor).  

**Application:** When clicking a g2 cell, if its original value is 1, flip self and left neighbor (if exists).  
**Uncertainty:** No observations for g2 when clicked on 0.  

---

## Glyph g3 Rules  
**Observation:** Clicking a g3 cell on value 1 flips only the cell itself.  
**Supporting Evidence:**  
- Step 3 (click F): g3 (value 1) flipped self (F).  
- Step 6 (click B): g3 (value 1) flipped self (B).  

**Application:** When clicking a g3 cell, if its original value is 1, flip only self.  
**Uncertainty:** No observations for g3 when clicked on 0.  

---

## Summary  
- **g1**: Depends on original value (0 or 1).  
- **g2**: Only rule for value 1 is known (flip self and left).  
- **g3**: Only rule for value 1 is known (flip self).  
- **Unresolved Cases**: g2 and g3 rules for value 0 are not determined from this trajectory.
