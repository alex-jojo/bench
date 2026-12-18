---
name: state-prediction-p08-h02
description: |
  Skill for Transition Rules in Instance P08 with reused toggle operation
---

# Skill for Transition Rules in Instance P08

## Purpose
Applies glyph-specific transition rules to the P08 instance using a reusable toggle operation.

## When to Use
- When handling transition rules for the P08 instance
- As a specialized skill for glyph-based interactions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- The `toggle-cell-value` skill for base cell toggling

## Workflow
1. [reuse skill: toggle-cell-value | when: clicking a g1/g2 cell | provides: toggles clicked cell]
2. For a g3 cell, apply `toggle-cell-value` to the clicked cell and its down neighbor (if within bounds)
3. Clip at board boundaries and apply changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has changed
- Ensure neighboring cells remain unaffected
- Validate down neighbor toggling for g3 cells

## Constraints / Guardrails
- Only affects the clicked cell and its down neighbor (for g3)
- Applies regardless of glyph type
- Respects board boundaries (no changes for out-of-bounds neighbors)
- Requires `toggle-cell-value` skill for base operation

## Output
- The updated board state with the clicked cell's value flipped and any applicable neighbor changes
