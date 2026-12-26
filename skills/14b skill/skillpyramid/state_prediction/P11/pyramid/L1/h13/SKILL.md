---
name: state-prediction-p11-h13
description: |
  Transition Rules for Glyphs g1, g2, and g3 with Self-Toggle Delegation
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific transition rules for toggling cell states, delegating core self-toggle behavior to a reusable atomic operation while handling unique neighbor interactions.

## When to Use
When applying glyph-specific rules to toggle cell states on a 3x3 board, where self-toggle is universally required but neighbor interactions vary by glyph.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1
- A clicked cell identified by its position (A-I)
- Original board state to ensure simultaneous updates
- Glyph-specific neighbor interaction rules

## Workflow
1. **Identify the clicked cell's original value (0 or 1)**.
2. **Delegate self-toggle to [reuse skill: cell-toggle-self | when: any click | provides: toggle clicked cell's value]**.
3. **Apply glyph-specific neighbor interactions** (if any):
   - **g1**: If clicked as 0, flip diagonally down-right neighbor (if in bounds).
   - **g3**: If clicked as 1, flip right neighbor (if in bounds).
   - **g2**: No neighbor interactions.
4. **Update all affected cells simultaneously using original values**.
5. **Clip at board boundaries** and leave unaffected cells unchanged.

## Verification
- Confirm the clicked cell's value was toggled via [reuse skill: cell-toggle-self].
- Validate neighbor changes match glyph-specific rules (e.g., g1's down-right flip when clicked as 0).
- Ensure no unintended modifications beyond specified rules.

## Constraints / Guardrails
- Neighbor interactions are glyph-specific and must be explicitly defined.
- Self-toggle is always handled by [reuse skill: cell-toggle-self], ensuring consistency.
- Updates are applied simultaneously using original board state to avoid chained effects.

## Output
Board state with toggled clicked cell and any glyph-specific neighbor changes, all other cells unchanged.
