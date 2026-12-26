---
name: state-prediction-p11-h19
description: |
  Skill for Instance P11 with atomic self-toggle reuse
---

# Skill for Instance P11

## Purpose
Apply glyph-specific transition rules for Instance P11, leveraging a shared atomic self-toggle capability.

## When to Use
When executing predefined transition rules for glyphs g1, g3, and g2 on Instance P11's 3x3 grid.

## Inputs / Expected Context
- 3x3 grid with cells labeled 0 or 1 (A-I)
- Clicked cell identified by position (A-I)
- Original board state for simultaneous updates

## Workflow
1. Identify clicked cell's glyph and original value (0/1)
2. [reuse skill: cell-toggle-self | when: any click | provides: self-value flip]
3. For g1: If original value was 1, also flip down neighbor (if within bounds)
4. For g3: If original value was 1, flip right neighbor only if it was 0
5. For g2: No observable behavior (insufficient data)
6. Apply all changes simultaneously using original values

## Verification
- Confirm clicked cell value is flipped (via reuse reference)
- Verify neighbor modifications match glyph-specific rules
- Ensure no unintended state changes beyond specified rules

## Constraints / Guardrails
- Neighbor interactions remain glyph-specific and non-reusable
- Reuse reference only handles self-toggle, not neighbor effects
- g2 remains unresolved due to lack of interaction data
- All updates use original board state for simultaneous application

## Output
Board state with:
- Clicked cell toggled (via cell-toggle-self)
- Glyph-specific neighbor modifications applied
- g2 cells unchanged (due to insufficient data)
