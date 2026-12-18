---
name: board-transition-rules-g1-g2-g3
description: |
  Unified rules for glyph-specific cell transitions in P05, accounting for cell value and neighbor interactions
---

# Board Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define deterministic cell transition rules for glyphs g1, g2, and g3 based on cell value and neighbor interactions, ensuring consistent behavior across all board configurations.

## When to Use
Apply these rules when a cell is clicked, using the original board state before the click to determine updates.

## Inputs / Expected Context
- Board state with cells labeled A-I (3x3 grid)
- Glyph type of the clicked cell (g1, g2, or g3)
- Original value (0 or 1) of the clicked cell

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.
3. **Apply Glyph-Specific Rule**:
   - **g1**: 
     - If value is **1**: Flip the cell and its **down neighbor** (if within bounds). 
     - If value is **0**: Flip the cell only. 
   - **g2**: 
     - Flip the cell only (no neighbor interactions). 
   - **g3**: 
     - If value is **1**: Flip the cell and its **right neighbor** (if within bounds). 
     - If value is **0**: Flip the cell only. 
4. **Boundary Handling**: 
   - For g1, if the down neighbor is out of bounds (e.g., bottom row), only flip the cell.
   - For g3, if the right neighbor is out of bounds (e.g., rightmost column), only flip the cell.
5. **Simultaneous Update**: Apply all changes using the original board state before the click.

## Verification
- Confirm that flipping follows the specified glyph and value-based rules.
- Ensure boundary conditions (e.g., edge cells) are handled correctly.

## Constraints / Guardrails
- Rules apply only to the clicked cell and its neighbors as defined.
- Neighbors outside the board are ignored (no changes).
- No chained effects or intermediate rewards are considered.

## Output
- Updated board state with flipped cells according to the defined rules.
