---
name: state-prediction-p11-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with atomic toggle reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific state transition rules while reusing a shared atomic toggle operation for the core cell-flipping behavior.

## When to Use
When applying glyph-specific state transitions to a 3x3 board with cells labeled 0/1, where the core toggle operation is universally applicable across all glyphs.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1
- A clicked cell identified by its position (A-I)
- Glyph-specific rules for neighbor interactions

## Workflow
1. [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell]
2. If the clicked cell's glyph is g1 and it is in column 3:
   - Flip its down neighbor (if within bounds)

## Verification
Confirm:
- The clicked cell's value has been toggled via the shared atomic operation
- For g1 in column 3, the down neighbor's value has been flipped
- No unintended cell modifications outside the defined rules

## Constraints / Guardrails
- Neighbor interaction rules are glyph-specific and must be applied after the shared toggle
- The shared toggle operation must be used for all glyphs
- Column 3 boundary checks are required for g1's down neighbor

## Output
Board state with:
- Clicked cell toggled via atomic operation
- Additional neighbor changes as per glyph-specific rules (only for g1 in column 3)
