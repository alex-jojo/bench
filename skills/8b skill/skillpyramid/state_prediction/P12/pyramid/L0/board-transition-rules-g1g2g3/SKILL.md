---
name: board-transition-rules-g1g2g3
description: |
  Unified glyph-specific transition rules with value-dependent neighbor interactions on a 3x3 board
---

# Unified Glyph Transition Rules for g1, g2, g3

## Purpose
Define cell state transitions for glyphs g1, g2, g3 based on clicked cell value (0/1) and neighbor relationships. Applies to 3x3 boards with boundary clipping.

## When to Use
- Clicking any cell with glyph g1, g2, or g3
- When applying simultaneous state updates using original board values

## Inputs / Expected Context
- Board state as a 3x3 grid (ABCDEFGHI)
- Clicked cell identifier (A-I)
- Original cell value (0 or 1) before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3)
2. **Check Value**: Confirm the clicked cell's original value (0 or 1)
3. **Apply Glyph Rules**:
   - **g1**: 
     - If value is 0: Flip itself and down-right neighbor (if exists)
     - If value is 1: Flip itself and right neighbor (if exists)
   - **g2**: 
     - If value is 0: Flip itself and left neighbor (if exists)
     - If value is 1: Flip itself and up neighbor (if exists)
   - **g3**: 
     - Always flip itself (no neighbor effects)
4. **Boundary Handling**: Ignore out-of-bounds neighbors
5. **Simultaneous Updates**: Apply all changes based on original board state

## Verification
- Check that clicked cell flips (0↔1)
- Confirm neighbor flips only when specified by glyph rules
- Ensure boundary cells ignore non-existent neighbors

## Constraints / Guardrails
- Rules apply only to the clicked cell and its defined neighbors
- Neighbor interactions depend on clicked cell's original value
- No chaining or sequential updates - all changes are simultaneous

## Output
- Updated board state with flipped cells per glyph-specific rules
- No changes to unmentioned cells
