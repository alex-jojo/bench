---
name: state-prediction-p07-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 with Toggle Reuse
---

# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific state transition rules using a reusable toggle operation for core cell state inversion.

## When to Use
- When handling cell clicks with glyph-specific behavior
- As part of state prediction tasks requiring both basic toggles and conditional neighbor interactions

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check State:** Confirm the cell's state (0 or 1) **before** the click.  
3. **Apply Base Toggle:**  
   [reuse skill: toggle-cell-state | when: any cell click | provides: state inversion]  
4. **Handle Glyph-Specific Logic:**  
   - **g1/g2:** No additional operations required (base toggle completes the rule).  
   - **g3:**  
     - If state is **0**, toggle adjacent cells (up, down, left, right).  
     - If state is **1**, no additional operations required.  
5. **Boundary Handling:** Clip at board edges (e.g., no cells to toggle for corner cells).  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) via the toggle operation.  
- For g3, verify adjacent cells are toggled when the original state was 0.  
- Ensure no unintended modifications to non-target cells.  

## Constraints / Guardrails
- Relies on `toggle-cell-state` for core state inversion.  
- g3's neighbor interaction logic must be explicitly implemented.  
- Assumes valid cell identifier (A-I) and glyph type.  
- Applies changes based on pre-click state using the original board.  

## Output
- Updated cell state (0 ↔ 1) for the clicked cell.  
- Optional: Adjacent cells toggled for g3 when original state was 0.
