---
name: state-prediction-p10-h16
description: |
  Skill: Glyph-specific transition rules with atomic toggle reuse
---

# Glyph-specific Transition Rules

## Purpose
Applies glyph-specific state transitions using an atomic toggle operation for clicked cells, with neighbor modifications based on glyph type and cell state.

## When to Use
- When handling state transitions for glyphs g1, g2, and g3
- When a cell's value and neighbors need to be updated based on glyph rules

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for neighbor calculations and boundary checks)

## Workflow
1. **Identify the glyph** of the clicked cell.
2. **Check its current state (0 or 1)**.
3. **Apply the corresponding rule** based on the glyph and state:
   - For **g1**: 
     - [reuse skill: toggle-clicked-cell | when: clicked cell is toggled | provides: toggles the clicked cell] 
     - If state is 0: toggle **down neighbor**
     - If state is 1: no additional neighbors
   - For **g2**: 
     - [reuse skill: toggle-clicked-cell | when: clicked cell is toggled | provides: toggles the clicked cell] 
     - If state is 0: toggle **left and down neighbors**
     - If state is 1: toggle **right and up neighbors**
   - For **g3**: 
     - [reuse skill: toggle-clicked-cell | when: clicked cell is toggled | provides: toggles the clicked cell] 
     - If state is 0: toggle **left neighbor**
     - If state is 1: toggle **down neighbor** (clipped at boundaries)
4. **Simultaneously update all affected cells** using the original board state.
5. **Clip at boundaries** (e.g., no down neighbor for bottom cells).

## Verification
- Confirm the clicked cell's value has been toggled
- Verify neighbor toggles match glyph-specific rules
- Ensure no unintended changes to untargeted cells

## Constraints / Guardrails
- Only affects specified neighbors based on glyph rules
- Clips at board boundaries for out-of-range neighbors
- Does not trigger chained updates or neighbor-dependent rules
- Maintains original behavior for unobserved interactions

## Output
The updated state of the clicked cell and its neighbors according to glyph-specific rules
