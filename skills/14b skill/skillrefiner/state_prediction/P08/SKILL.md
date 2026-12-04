---
name: p08-next-state
description: Predict the complete state after one action.
---

## Transition rules

**Core Rules:**
1. Clicking any cell toggles its value (0→1 or 1→0) regardless of glyph.
2. Neighbor effects depend on glyph and pre-click state:
   - **g1**: 
     - If clicked cell is 0: toggle self and cell below.
     - If clicked cell is 1: toggle self to 0.
   - **g2**: 
     - If clicked cell is 0: toggle self and right neighbor.
     - If clicked cell is 1: toggle self to 0.
   - **g3**: 
     - If clicked cell is 0: toggle self and right neighbor.
     - If clicked cell is 1: toggle self to 0 and right neighbor.
3. All changes apply simultaneously using the pre-click state.
4. Boundary clipping applies (no wrap-around).

**Guardrails:**
- For glyphs g1/g3, require ≥2 consistent observations of the same glyph-state combination (e.g., g1 clicked on 1) across distinct board contexts before applying neighbor rules.
- Default to self-only toggle if glyph-state combination lacks sufficient observational support.

**Exceptions:**
- If a cell is 0 and its glyph has no neighbor effects defined for that state (e.g., g1 clicked on 1), only self-toggle occurs.