---
name: state-prediction-p10-h09
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Glyph g1
**Evidence**: Clicking button B (g1) when it was `0` flipped it to `1` (Trajectory H09, Step 1). No other observations of g1 clicks exist.  
**Rule**: When a `g1` button is clicked, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle cell value]. The effect on neighbors is unknown (no evidence).  
**Application**: Clicking a `g1` cell toggles its value (0 ↔ 1) using the shared operation. If the cell is `1`, the rule is untested.

---

## Glyph g2
**Evidence**: Clicking buttons E and F (both `g2`) when they were `1` flipped them to `0` (Trajectory H09, Steps 2 and 4). No observations of `g2` clicks on `0` exist.  
**Rule**: When a `g2` button is clicked, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle cell value]. The effect on neighbors is unknown (no evidence).  
**Application**: Clicking a `g2` cell toggles its value (0 ↔ 1) using the shared operation. If the cell is `0`, the rule is untested.

---

## Glyph g3
**Evidence**: Clicking button I (g3) when it was `1` flipped it to `0` and also flipped its left neighbor H from `1` to `0` (Trajectory H09, Step 3).  
**Rule**: When a `g3` button is clicked, [reuse skill: toggle-clicked-cell-value | when: cell is clicked | provides: toggle cell value]. Additionally, if the original value is `1`, the **left neighbor** is flipped (if it exists).  
**Application**: Clicking a `g3` cell toggles its value (0 ↔ 1) using the shared operation. If the cell is `0`, the rule is untested. The left neighbor effect is untested for `0` and edge positions.

---

## Unresolved Cases
- **g1** and **g2** rules for `1` (clicked on `1`) are untested.  
- **g3** rule for `0` (clicked on `0`) is untested.  
- Neighbor interactions for **g1** and **g2** are not observed.  

**Note**: The core toggle operation for all glyphs is now delegated to `toggle-clicked-cell-value` via explicit reuse references. Glyph-specific neighbor rules remain as observed.
