---
name: state-prediction-p06-h19
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1
**Observations**:  
- **Trajectory H19, Step 5**: Clicking E (g1) when it was `1` caused E to flip to `0`, and neighbors D (left), F (right), and H (down) flipped.  
  - **Before**: E=1, D=1, F=0, H=1  
  - **After**: E=0, D=0, F=1, H=0  

**Rule**:  
When clicking a `g1` cell with value `1`, flip the clicked cell and its **left, right, and down** neighbors.  

**Application**:  
- For any `g1` cell with value `1`, flip the cell and its immediate left, right, and down neighbors (if within bounds).  
- **Unresolved**: No data for `g1` when clicked is `0`.

---

## Glyph g2
**Observations**:  
- **Trajectory H19, Step 3**: Clicking H (g2) when it was `0` caused H, E (up), and G (left) to flip.  
  - **Before**: H=0, E=0, G=0  
  - **After**: H=1, E=1, G=1  

- **Trajectory H19, Step 6**: Clicking C (g2) when it was `1` caused C, B (left), and D (down-left) to flip.  
  - **Before**: C=1, B=0, D=1  
  - **After**: C=0, B=1, D=0  

**Rule**:  
- **When clicked is `0`**: Flip the clicked cell, its **up**, and **left** neighbors.  
- **When clicked is `1`**: Flip the clicked cell, its **left**, and **down-left** neighbors (if within bounds).  

**Application**:  
- For `g2`, apply the rule based on the clicked cell's original value.  
- **Unresolved**: No data for `g2` when clicked is `0` in some contexts (e.g., right or down neighbors).

---

## Glyph g3
**Observations**:  
- **Trajectory H19, Step 1**: Clicking F (g3) when it was `1` caused F to flip to `0`.  
- **Trajectory H19, Step 2**: Clicking B (g3) when it was `1` caused B to flip to `0`.  

**Rule**:  
- **When clicked is `1`**: Flip the clicked cell.  
- **When clicked is `0`**: **Unresolved** (no observed transitions).  

**Application**:  
- For `g3`, only the `1` case is confirmed. When clicked is `1`, flip the cell.  
- **Unresolved**: No data for `g3` when clicked is `0`.

---

## Summary
- **g1**: Confirmed rule for `1` (flip self, left, right, down).  
- **g2**: Confirmed rules for `0` (flip self, up, left) and `1` (flip self, left, down-left).  
- **g3**: Confirmed rule for `1` (flip self).  
- **Unresolved**: No data for `g3` when clicked is `0`, and limited context for `g2` when clicked is `0` in all neighbor directions.  

**Use with caution**: Apply rules strictly based on observed conditions. Unresolved cases may require further testing.
