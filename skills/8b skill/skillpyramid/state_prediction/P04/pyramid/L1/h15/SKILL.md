---
name: state-prediction-p04-h15
description: |
  Skill for P04: Transition Rules for Glyphs g1, g2, g3 with shared flip operation
---

# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules to a 3x3 board using a shared cell-flipping operation.

## When to Use
When resolving state transitions for glyphs g1, g2, and g3 in the P04 benchmark task.

## Inputs / Expected Context
- The clicked cell's glyph type (g1, g2, or g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. [reuse skill: flip-cell-value | when: cell is clicked | provides: base flip operation]
2. For glyph g1:
   - If value is 1: Flip cell (via shared skill) and leave neighbors unchanged
   - If value is 0: Flip cell (via shared skill) and flip left neighbor (if exists)
3. For glyph g2:
   - If value is 1: Flip cell (via shared skill) and flip right neighbor (if exists)
   - If value is 0: Flip cell (via shared skill) and flip left neighbor (if exists)
4. For glyph g3:
   - If value is 1: Flip cell (via shared skill) and flip cell below (if exists)
   - If value is 0: Flip cell (via shared skill) with no neighbor changes

## Verification
Confirm the clicked cell is flipped (0→1 or 1→0) and verify neighbor changes match glyph-specific rules.

## Constraints / Guardrails
- Only affects the clicked cell and its explicitly defined neighbors
- Preserves board boundaries by ignoring out-of-range neighbors
- Maintains atomic updates using original board state

## Output
The board state after applying glyph-specific transition rules with shared cell flipping
