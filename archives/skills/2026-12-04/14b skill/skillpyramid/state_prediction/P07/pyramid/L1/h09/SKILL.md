---
name: state-prediction-p07-h09
description: |
  Transition Rules for Glyphs in Instance P07
---

# Transition Rules for Glyphs in Instance P07

## Glyph g1
**Evidence**: Clicking button C (glyph g1) on a 0 cell (initial state: 0) toggled it to 1.  
**Rule**: Clicking a g1 button triggers the `cell-self-toggle` operation to invert the cell's value (0→1 or 1→0).  
**Application**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle cell value]  
**Unresolved Cases**: No evidence of neighbor effects. Neighboring cell behavior remains untested.

## Glyph g2
**Evidence**: 
- Clicking button F (glyph g2) on a 0 cell toggled it to 1.  
- Clicking button A (glyph g2) on a 1 cell toggled it to 0.  
**Rule**: Clicking a g2 button triggers the `cell-self-toggle` operation to invert the cell's value (0→1 or 1→0).  
**Application**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle cell value]  
**Unresolved Cases**: No evidence of neighbor effects. Neighboring cell behavior remains untested.

## Glyph g3
**Evidence**: 
- Clicking button B (glyph g3) on a 1 cell toggled it to 0.  
- Clicking button D (glyph g3) on a 0 cell toggled it to 1.  
**Rule**: Clicking a g3 button triggers the `cell-self-toggle` operation to invert the cell's value (0→1 or 1→0).  
**Application**: [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle cell value]  
**Unresolved Cases**: No evidence of neighbor effects. Neighboring cell behavior remains untested.

---

### Summary
All three glyphs (g1, g2, g3) follow the same transition rule: **clicking the button triggers the `cell-self-toggle` operation to invert the cell's value (0↔1)**, with no neighbor interactions. This rule applies regardless of glyph type or initial state. Neighbor effects remain untested and unimplemented. The skill now delegates the core toggle logic to the reusable `cell-self-toggle` capability.
