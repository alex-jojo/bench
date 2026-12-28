---
name: state-prediction-p03-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply glyph-specific state transitions by delegating base cell flipping to a reusable skill, with additional neighbor effects based on glyph type.

## When to Use
- When a cell is clicked and its state needs to be updated according to glyph-specific rules.
- As a composite skill that delegates core flipping operations to a lower-level skill.

## Inputs / Expected Context
- The clicked cell's original value (0 or 1).
- The cell's glyph (g1, g2, or g3).
- The original board state for neighbor calculations.

## Workflow
1. Identify the glyph of the clicked cell (g1, g2, or g3).
2. [reuse skill: cell-value-flip | when: clicked cell | provides: flipped value]  
   - Apply base cell flipping (0 ↔ 1) to the clicked cell.
3. Apply glyph-specific neighbor effects:
   - **g1:** Flip the right neighbor.
   - **g2:** No additional neighbors affected.
   - **g3:** Flip the down neighbor **only if** the down neighbor is 1.

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1).
- Validate neighbor flips match glyph-specific rules.
- Ensure boundary conditions (e.g., edge cells) are respected.

## Constraints / Guardrails
- Delegates base flipping to `cell-value-flip` for consistency.
- Neighbor flips are applied only when explicitly defined by the glyph.
- Assumes the clicked cell is within board bounds.

## Output
The board state is updated according to glyph-specific rules, with base flipping handled by the reusable `cell-value-flip` skill.
