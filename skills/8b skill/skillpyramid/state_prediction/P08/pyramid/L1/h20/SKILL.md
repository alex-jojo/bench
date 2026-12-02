---
name: state-prediction-p08-h20
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with shared toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a shared cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, and g3
- As a specialized skill that delegates base operations to a shared skill

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Glyph g1**:  
   [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: toggle value]  
   Always toggle the clicked cell regardless of its state.  

2. **Glyph g2**:  
   [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: toggle value]  
   If the cell is 0, check if a cell two positions to the right exists (e.g., column 1 → column 3). If so, toggle it.  

3. **Glyph g3**:  
   [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: toggle value]  
   Always toggle the clicked cell regardless of its state.  

## Verification
- Confirm the clicked cell's value has flipped
- Ensure additional toggles for g2 cells are applied when the cell was 0
- Validate boundary conditions where no extra cells exist

## Constraints / Guardrails
- Does not affect neighboring cells (per observed trajectory data)
- Clips at board boundaries (no action taken for out-of-bounds cells)
- Does not trigger chained clicks

## Output
The clicked cell's value is inverted (0 ↔ 1), with glyph-specific additional effects for g2 cells.
