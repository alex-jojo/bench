---
name: state-prediction-p04-glyph-transition
description: |
  Unified transition rules for glyphs g1, g2, g3 with state-dependent neighbor toggling and boundary clipping
---

# Glyph Transition Rules for Instance P04

## Purpose
Define consistent transition rules for glyphs g1, g2, and g3 based on cell state (0 or 1) and neighbor direction, with boundary clipping.

## When to Use
- Clicking a cell with glyph g1, g2, or g3
- Applying state-dependent neighbor toggling
- Clipping changes at board boundaries

## Inputs / Expected Context
- Current board state (0 or 1 for each cell)
- Glyph type of the clicked cell (g1, g2, or g3)
- Cell position (row, column) for neighbor calculations

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Check the cell's value** (0 or 1) **before** the click.
3. **Apply the rule** based on glyph and value:
   - **g1**: Toggle the cell itself (no neighbor effects).
   - **g2**:
     - If value is **1**: Toggle the cell and the cell to the **right** (if within bounds).
     - If value is **0**: Toggle the cell and the cell to the **left** (if within bounds).
   - **g3**:
     - If value is **1**: Toggle the cell and the cell to the **left** (if within bounds).
     - If value is **0**: Toggle the cell and the cell to the **right** (if within bounds).
4. **Clip at boundaries**: If the neighbor is out of bounds, only toggle the cell itself.
5. **Simultaneously update all cells** using the original board state before the click.

## Verification
- Confirm that toggling follows the specified direction for each glyph and state.
- Validate that boundary cells only affect valid neighbors or themselves.
- Ensure all changes are applied simultaneously using the original board state.

## Constraints / Guardrails
- **No chained clicks**: Only the clicked cell's rule is applied.
- **Boundary clipping**: Out-of-bounds neighbors are ignored.
- **State dependency**: Rules are strictly based on the cell's value before clicking.
- **Neighbor direction**: Direction (left/right) is determined by glyph and state, not cell position.

## Output
- Updated board state with toggled cells according to the rules.
- No changes to unclicked cells.
