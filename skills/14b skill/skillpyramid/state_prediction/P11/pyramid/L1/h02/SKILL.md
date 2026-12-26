---
name: state-prediction-p11-h02
description: |
  Skill for Instance P11 with self-toggle reuse
---

# Skill for Instance P11

## Purpose
Leverage the [cell-toggle-self] atomic operation to toggle individual cells (g1, g2, g3) without affecting neighbors, as validated by observed transitions in trajectory H02.

## When to Use
When clicking any glyph (g1, g2, g3) in Instance P11 and the goal requires flipping the clicked cell's value (0↔1) independently of neighbors.

## Inputs / Expected Context
- Board state with cells labeled 0 or 1
- Clicked cell identified by position (A-I)
- No neighbor interaction requirements (per observed evidence)

## Workflow
1. Identify the clicked cell's current value (0 or 1).
2. [reuse skill: cell-toggle-self | when: clicking any glyph | provides: atomic self-toggle]
3. Confirm the clicked cell's value is flipped (0→1 or 1→0) with no changes to other cells.

## Verification
Ensure the clicked cell's value is inverted and all other cells remain unchanged, matching the behavior of [cell-toggle-self].

## Constraints / Guardrails
- Only applies to self-toggle behavior (no neighbor effects)
- Assumes board updates use original values simultaneously
- Does not handle glyph-specific neighbor rules (see related skills for full behavior)

## Output
Board state with exactly one cell toggled (clicked cell), all others unchanged.
