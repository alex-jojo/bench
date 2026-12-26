---
name: state-prediction-p03-h07
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Evidence**: Clicking g1 (buttons B, H, I) triggers specific neighbor updates based on the clicked cell's value:
- **When clicked cell is 1**: Flip the clicked cell and its **right** and **down** neighbors.  
  - Example: Clicking B (1) flipped B, C (right), and E (down).  
  - Example: Clicking H (1) flipped H and I (right).  
- **When clicked cell is 0**: Flip the clicked cell only.  
  - Example: Clicking H (0) flipped H to 1, with no neighbor changes.

**Application**:  
When a g1 button is clicked:  
1. Check the clicked cell's original value (0 or 1).  
2. If 1: Flip the clicked cell and its **right** and **down** neighbors (if within bounds).  
3. If 0: Flip the clicked cell only.  

**Uncertainty**: No evidence for other neighbor stencils (e.g., left/up) for g1.  

---

## Glyph g2
**Evidence**: Clicking g2 (buttons A, C, F) only flips the clicked cell itself, with no neighbor changes.  
- Example: Clicking A (1) flipped A to 0, with no other changes.  

**Application**:  
When a g2 button is clicked:  
1. Flip the clicked cell regardless of its original value.  
2. No neighbor updates are triggered.  

**Uncertainty**: Only one observed click (A) for g2. No data on neighbor interactions.  

---

## Glyph g3
**Evidence**: Clicking g3 (buttons D, E, G) sometimes flips the clicked cell when it is 1, but other times has no effect.  
- Example: Clicking E (1) flipped E to 0 (step 5), but clicking E (1) again had no effect (step 7).  
- Example: Clicking D (1) had no effect (step 6).  

**Application**:  
When a g3 button is clicked:  
1. If the clicked cell is **1**, flip it.  
2. If the clicked cell is **0**, no change.  

**Uncertainty**: Inconsistent results for g3 (steps 5, 6, 7). Likely missing data or boundary conditions.  

---

## Summary
- **g1**: Conditional flips for right/down neighbors based on clicked cell value.  
- **g2**: Always flips the clicked cell only.  
- **g3**: Flips the clicked cell if it is 1, but observed behavior is inconsistent.  

**Cited Trajectory**: H07 (steps 1–8).  
**Unresolved Cases**: g3's rule requires further observations.
