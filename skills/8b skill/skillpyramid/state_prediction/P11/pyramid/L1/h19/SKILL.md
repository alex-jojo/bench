---
name: state-prediction-p11-h19
description: |
  Skill for Transition Rules in P11 with reused toggle operation
---

# Skill for Transition Rules in P11

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells.

## When to Use
- When applying transition rules for P11 puzzle
- As a composite skill combining base operations with glyph-specific logic

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes

## Workflow
1. [reuse skill: toggle-clicked-cell | when: cell is clicked | provides: value toggle]
2. Identify the glyph of the clicked cell (g1/g2/g3)
3. Apply glyph-specific neighbor interaction rules based on original values
4. Apply changes simultaneously using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Validate glyph-specific neighbor interactions match expected patterns
- Ensure no unintended side effects from reused operations

## Constraints / Guardrails
- Neighbor interactions must follow glyph-specific rules
- Must use original board state for all updates
- Only applies to cells with glyphs g1, g2, or g3

## Output
- The clicked cell's value is flipped (0↔1)
- Glyph-specific neighbor interactions applied as per rules
- All other cells remain unchanged
