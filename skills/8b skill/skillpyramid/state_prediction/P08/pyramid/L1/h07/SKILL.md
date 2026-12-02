---
name: state-prediction-p08-h07
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with Reused Toggle Operation
---

# Skill: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific transition rules using a reusable toggle operation for all cells.

## When to Use
- When handling transitions for glyphs g1, g2, or g3 in the 3x3 grid
- As a specialized skill that builds on the base toggle operation

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle value]
2. If the glyph is g3 and the original value was 1:
   a. Toggle adjacent cells (B and D for A, etc.) as defined in the boundary behavior
   b. Clip at board boundaries for out-of-bounds cells

## Verification
- Confirm the clicked cell's value has flipped using toggle-cell-value
- Ensure adjacent cells are toggled for g3 when the original value was 1
- Validate no other cells were modified

## Constraints / Guardrails
- Does not affect neighboring cells for g1/g2
- Clips at board boundaries for g3's adjacent toggles
- Does not trigger chained clicks
- Preserves the untested g3 when 0 case as per original skill

## Output
The clicked cell's value is toggled (0 ↔ 1), with additional adjacent toggles for g3 when the original value was 1
