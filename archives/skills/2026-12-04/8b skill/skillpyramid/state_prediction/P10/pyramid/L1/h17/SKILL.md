---
name: state-prediction-p10-h17
description: |
  Skill: Glyph-Specific Transition Rules Built on Base Toggle Operation
---

# Glyph-Specific Transition Rules

## Purpose
Apply glyph-specific transition rules based on a foundational cell toggle operation, handling state changes and neighbor interactions according to observed patterns.

## When to Use
- When resolving transitions for glyphs g1, g2, or g3
- As a layered skill atop the base toggle-cell-value operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, or g3)

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the state** of the clicked cell before the click (0 or 1).  
3. **Apply the base toggle** using [reuse skill: toggle-cell-value | when: cell toggle | provides: 0 ↔ 1 flip].  
4. **Apply glyph-specific neighbor rules:**  
   - **For g1**: No additional neighbor changes.  
   - **For g2**:  
     - If clicked cell was 1 → Flip the cell to the right (if within bounds).  
     - If clicked cell was 0 → Flip the cell to the left (if within bounds).  
   - **For g3**:  
     - If clicked cell was 1 → Flip the cell to the left (if within bounds).  
5. **Simultaneously update** all affected cells using the original board state.

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1) via the base toggle.  
- Validate glyph-specific neighbor flips match observed patterns (e.g., g2 right/left, g3 left).  
- Ensure no unintended changes to non-target cells.

## Constraints / Guardrails
- Only affects the clicked cell and its neighbors as defined by glyph rules.  
- Respects board boundaries (no wrap-around).  
- Must be applied simultaneously with other cell changes.  
- Glyph-specific neighbor rules override the base toggle's isolation.

## Output
The clicked cell's value is flipped (0 ↔ 1) via the base operation, with glyph-specific neighbor modifications applied as defined.
