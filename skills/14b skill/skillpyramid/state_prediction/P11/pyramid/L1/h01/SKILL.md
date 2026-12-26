---
name: state-prediction-p11-h01
description: |
  Skill for Instance P11
---

# Skill for Instance P11

## Purpose
Implement glyph-specific toggle behavior for Instance P11 by delegating core self-toggle logic to a shared atomic operation.

## When to Use
When executing state transitions for glyphs g1, g2, or g3 in Instance P11, where the primary action is to toggle the clicked cell's value.

## Inputs / Expected Context
- Board state with cells labeled 0/1 (A-I)
- Clicked cell identifier (A-I)
- Glyph-specific rules for neighbor interactions (if applicable)

## Workflow
1. Identify the clicked cell's glyph and current value (0/1)
2. [reuse skill: cell-toggle-self | when: any glyph clicked | provides: toggle cell value]
3. Apply glyph-specific neighbor rules (if defined) using original board state
4. Update board state with simultaneous changes

## Verification
Confirm the clicked cell's value is flipped (0↔1) and no unintended cell modifications occurred.

## Constraints / Guardrails
- Neighbor interaction rules (if present) must be applied separately
- Only the clicked cell's value is directly modified by this skill
- Requires original board state for simultaneous updates

## Output
Board state with clicked cell toggled (0↔1) and any glyph-specific neighbor changes applied
