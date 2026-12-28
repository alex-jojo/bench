---
name: state-transition-rules-g1-g2-g3
description: |
  Core state-transition rules for glyphs g1, g2, and g3, defining cell flips and neighbor effects based on glyph and cell value.
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implements core state transitions for glyphs g1, g2, and g3, including cell flips and neighbor modifications based on the clicked cell's value and glyph type.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To apply standardized state transitions for all three glyphs.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: core state transition logic]
2. Apply glyph-specific rules:
   - **g1**: 
     - If the cell is **0**, flip it to **1** and flip the **down neighbor** (if exists) to **1**.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
   - **g2**: 
     - If the cell is **0**, flip it to **1** with no neighbor changes.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
   - **g3**: 
     - If the cell is **0**, flip it to **1** and flip the **right neighbor** (if exists) to **1**.
     - If the cell is **1**, flip it to **0** with no neighbor changes.
3. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules based on observed patterns in the trajectory; untested cases require refinement.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
