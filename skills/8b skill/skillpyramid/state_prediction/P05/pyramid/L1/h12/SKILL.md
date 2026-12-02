---
name: state-prediction-p05-h12
description: |
  Skill: Glyph Transition Rules for Board Manipulation with g2 Toggle Delegation
---

# Skill: Glyph Transition Rules for Board Manipulation

## Purpose
Define glyph transition rules for board manipulation, delegating g2 toggling to a shared atomic skill.

## When to Use
- When applying click-based state transitions to g1, g2, or g3 glyphs.
- When handling board state updates based on trajectory H12 evidence.

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- Glyph type (g1, g2, or g3) of the clicked cell.
- Original board state before any changes.

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check State**: Verify the cell's state (0 or 1) **before** the click.
3. **Apply Transition**:
   - For g2: [reuse skill: state-prediction-p05-g2-toggle | when: clicking g2 | provides: toggle]
   - For g3: Flip the clicked cell's state (0 → 1 or 1 → 0).
   - For g1: Flip the clicked cell's state (0 → 1 or 1 → 0).
4. **Preserve Neighbors**: Leave neighboring cells unchanged.
5. **Simultaneous Updates**: Apply all changes based on the original board state.

## Verification
- Confirm the clicked cell's state flips as per its glyph's rule.
- Ensure no unintended modifications to other cells or glyphs.
- Validate neighbor cells remain unchanged.

## Constraints / Guardrails
- Only applicable to g2 cells (A, C, G) for the shared toggle skill.
- Does not affect neighboring cells or other glyphs (g1, g3).
- Assumes no chained interactions or delayed effects.
- Must be used with original board state for simultaneous updates.

## Output
- Updated cell state according to glyph-specific rules.
- Unchanged neighboring cells and other glyphs.
