---
name: state-prediction-p07-h10
description: |
  Skill: Transition Rules for Glyphs g1, g2, and g3 with basic flip delegation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, delegating g1/g2 flipping to a reusable basic flip skill.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires neighbor interactions for g3
- Needs atomic g1/g2 flipping without neighbor effects

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- Explicit trigger for g1/g2 flipping

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph
2. **Check Glyph Type**:
   - [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 click | provides: atomic flip]
   - For g3: Check clicked cell value
3. **Apply Rules**:
   - For g3: If value is 1, toggle itself and left neighbor; if 0, toggle only itself
4. **Preserve Neighbors**: Leave all adjacent cells unchanged
5. **Apply Simultaneously**: Execute all changes using the original board state

## Verification
- Confirm g1/g2 cells are flipped via basic-flip
- Validate g3 rules (self + left neighbor for value 1)
- Ensure no neighboring cells changed unless specified
- Confirm operations used original board state

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs
- g1/g2 flipping strictly follows basic-flip constraints
- g3 rules require explicit value checks
- Boundary handling: Neighbors outside the board are ignored

## Output
- Updated board state with:
  - g1/g2 cells flipped via basic-flip
  - g3 cells modified according to their value (self + left neighbor if 1)
- All other cells remain unchanged
