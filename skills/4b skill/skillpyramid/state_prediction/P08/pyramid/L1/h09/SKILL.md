---
name: state-prediction-p08-h09
description: |
  State-Transition Rules for Glyphs g1, g2, g3 with Core Flip Delegation
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose  
Applies state transition rules for glyphs g1, g2, g3, delegating core cell flip operations to a reusable atomic skill.

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state or applying glyph-specific neighbor effects.

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  
- Original board state for simultaneous updates.

## Workflow  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. [reuse skill: cell-flip-atomic | when: clicked cell is g1, g2, or g3 | provides: flip the cell without neighbors]  
   - For **g1**: Apply neighbor effects (directly below for 0, directly above for 1).  
   - For **g2**: Apply neighbor effects (directly left for 1).  
   - For **g3**: Apply neighbor effects (directly right for 0).  
4. **Clip at boundaries** (e.g., no cell below for row 3, no cell to the right for column 3).  
5. **Apply all changes simultaneously** using the original board state.

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure neighbor effects are applied as per glyph-specific rules.  
- Validate no unintended changes occur to adjacent cells beyond specified stencils.

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and modified only per glyph-specific rules.  
- No neighbor-based rules or stencils are applied outside glyph-specific definitions.  

## Output  
- The clicked cell's value is flipped (0↔1) with glyph-specific neighbor effects applied.  
- All other cells remain unchanged unless modified by specified stencils.
