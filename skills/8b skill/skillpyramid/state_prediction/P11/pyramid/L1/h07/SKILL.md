---
name: state-prediction-p11-h07
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 (reused toggle operation)
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules by reusing the core toggle operation for clicked cells. This skill delegates the fundamental cell toggle to a shared atomic skill, with glyph-specific logic as additional layers.

## When to Use
- When applying transition rules for glyphs g1, g2, or g3
- As a base skill for glyph-specific behavior composition

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: toggle value]

## Verification
- Confirm the clicked cell's value has flipped
- Ensure no neighboring cells have been modified

## Constraints / Guardrails
- No neighbor interactions are allowed
- Must use the original board state for all updates
- Applies to all glyphs (g1, g2, g3) as the base operation

## Output
- The clicked cell's value is flipped (0↔1)
- All other cells remain unchanged
