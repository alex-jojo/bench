---
name: state-prediction-p08-h15
description: |
  Skill for Glyph-Specific Transitions Using Core Toggle Operation
---

# Glyph-Specific Transitions Using Core Toggle Operation

## Purpose
Applies glyph-specific click rules by delegating cell value toggling to a shared atomic skill, while preserving glyph-based behavior constraints.

## When to Use
- When handling click interactions for buttons with glyphs g1, g2, or g3
- As a specialized wrapper for the core toggle operation with glyph-specific context

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click

## Workflow
[reuse skill: toggle-cell-value | when: clicking a cell with glyph g1, g2, or g3 | provides: toggles cell value]
1. Identify the clicked cell's glyph and value
2. Execute the core toggle operation via the referenced skill
3. Leave all neighboring cells unchanged
4. Apply the change simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected
- Validate that glyph-specific constraints are preserved

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Assumes the toggle-cell-value skill handles base flipping logic

## Output
- The updated board state with the clicked cell's value flipped
