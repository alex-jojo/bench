---
name: state-prediction-p03-h04
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply state transitions for glyphs g1, g2, and g3, delegating core cell-flipping logic to a reusable base skill.

## When to Use
- When processing clicks on cells with glyphs g1, g2, or g3.
- As a specialized implementation of base cell-flipping behavior with glyph-specific neighbor rules.

## Inputs / Expected Context
- Clicked cell's original value (0 or 1)
- Clicked cell's glyph (g1, g2, or g3)
- Original values of neighboring cells

## Workflow
1. Identify the glyph of the clicked cell.
2. Check the original value of the clicked cell.
3. [reuse skill: cell-value-flip | when: cell clicked | provides: value flip]
4. Apply glyph-specific neighbor updates:
   - For g1: Update neighbors based on neighbor_table_00_01_10_11
   - For g2 and g3: No neighbor changes
5. Apply all changes simultaneously using original board state.

## Verification
- Confirm cell value flipped (0 ↔ 1) via reuse reference
- Validate neighbor updates match glyph-specific rules
- Ensure no unintended changes to non-affected cells

## Constraints / Guardrails
- Delegates core flipping operation to base skill
- Maintains glyph-specific neighbor rules for g1
- Assumes valid board boundaries and cell states
- Does not handle edge cases beyond provided trajectory

## Output
Updated board state with flipped cell value and glyph-specific neighbor changes
