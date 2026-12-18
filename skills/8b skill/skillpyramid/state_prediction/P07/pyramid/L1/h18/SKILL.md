---
name: state-prediction-p07-h18
description: |
  Skill for P07: Button Transition Rules with basic-flip reuse
---

# Skill for P07: Button Transition Rules

## Purpose
Apply transition rules for P07 buttons using atomic operations, including flipping g1/g2 cells.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires neighbor interaction rules for g3
- Needs atomic flipping for g1/g2 cells

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph
2. **Check Value**: Read original value (0 or 1) of clicked cell
3. **Apply Flip**: [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1/g2 | provides: cell flip]
4. **Handle Neighbors**: For g3, apply specific neighbor rules (unresolved)
5. **Preserve State**: Use original board for simultaneous updates

## Verification
- Confirm g1/g2 cells flip correctly via basic-flip
- Ensure g3 neighbor rules are applied as documented
- Validate operations use pre-click board state

## Constraints / Guardrails
- Only applies to g1/g2 for flipping (g3 requires separate handling)
- No neighbor effects for g1/g2 (handled by basic-flip)
- Requires explicit glyph confirmation before application

## Output
- Updated board state with g1/g2 flips and g3 neighbor rules applied
- All other cells remain unchanged
