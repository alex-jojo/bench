---
name: state-prediction-p06-h01
description: |
  Skill for Instance P06
---

# Skill for Instance P06

## Glyph g1 Transition Rule
**Evidence**: Clicking G (g1) when it was `1` toggled itself (G) and the right neighbor (H) from `1→0`.  
**Rule**: When a `g1` cell is clicked and its value is `1`, toggle itself and the cell to its right. If the cell is on the rightmost column, only toggle itself.  
**Application**: Identify the clicked `g1` cell. If its value is `1`, toggle itself and the right neighbor (clip at boundaries).  
**Unresolved**: No data for `g1` clicked on `0`.

---

## Glyph g2 Transition Rule
**Evidence**:  
- Clicking C (g2) when it was `1` toggled itself (C) and the left neighbor (B) from `1→0` and `0→1`.  
- Clicking C (g2) when it was `0` toggled itself (C) and the left neighbor (B) from `0→1` and `1→0`.  
**Rule**: When a `g2` cell is clicked, toggle itself and the cell to its left. If the cell is on the leftmost column, only toggle itself.  
**Application**: Identify the clicked `g2` cell. Toggle itself and the left neighbor (clip at boundaries).  
**Unresolved**: No data for `g2` clicked on a cell with no left neighbor (e.g., column 1).

---

## Glyph g3 Transition Rule
**Evidence**:  
- Clicking D (g3) when it was `0` toggled itself (D) from `0→1`.  
- Clicking B (g3) when it was `0` toggled itself (B) from `0→1`.  
**Rule**: When a `g3` cell is clicked and its value is `0`, toggle itself.  
**Application**: Identify the clicked `g3` cell. If its value is `0`, toggle itself.  
**Unresolved**: No data for `g3` clicked on `1` (effect unknown).  

---

### Summary
- **g1**: Toggles self and right neighbor on `1`.  
- **g2**: Toggles self and left neighbor regardless of value.  
- **g3**: Toggles self only when clicked on `0`.  
- **Unresolved Cases**: Behavior for `g1` on `0`, `g3` on `1`, and edge cases for `g2`/`g3` (e.g., leftmost column for `g2`).
