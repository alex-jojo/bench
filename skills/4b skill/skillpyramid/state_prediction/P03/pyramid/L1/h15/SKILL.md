---
name: state-prediction-p03-h15
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply consistent cell value flipping rules for glyphs g1, g2, and g3, delegating neighbor handling to specialized components.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- As a base implementation for higher-level state transition logic

## Inputs / Expected Context
- Clicked cell's original value (0 or 1)
- Clicked cell's glyph (g1, g2, or g3)
- Board state for neighbor validation

## Workflow
1. Identify the glyph of the clicked cell
2. Check the clicked cell's original value
3. [reuse skill: cell-value-flip | when: cell clicked | provides: value flip]
4. Verify the cell's value has flipped (0 ↔ 1)
5. Confirm no neighbor modifications occurred

## Verification
- Cell value toggles between 0 and 1
- Neighboring cells remain unchanged
- Glyph-specific behavior is preserved

## Constraints / Guardrails
- Applies to all glyphs (g1, g2, g3) uniformly
- Does not handle neighbor interactions or boundary conditions
- Assumes valid board coordinates
- Delegates neighbor management to specialized components

## Output
Clicked cell's value flipped (0 ↔ 1) with no changes to neighboring cells
