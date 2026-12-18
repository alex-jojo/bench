---
name: state-prediction-p03-h15
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 with reused toggle operation
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules for P03, reusing a standardized toggle operation for clicked cells.

## When to Use
When handling cell clicks for glyphs g1, g2, or g3 in the P03 task, after verifying the clicked cell's value and position.

## Inputs / Expected Context
- The clicked button's glyph (g1, g2, or g3)
- The clicked cell's original value (0 or 1)
- The cell's position on the 3x3 grid
- The original board state for simultaneous updates

## Workflow
1. **Identify the glyph** of the clicked button.
2. **Check the clicked cell's original value** (0 or 1).
3. **Apply the toggle-cell operation** to the clicked cell:
   ```text
   [reuse skill: toggle-cell | when: cell toggle | provides: 0 ↔ 1 flip]
   ```
4. **Apply glyph-specific neighbor rules** based on the original board state:
   - **For g1**: Flip the clicked cell (handled by toggle-cell) and its **right neighbor** (if it exists).
   - **For g2/g3**: Only flip the clicked cell (no neighbor interactions).
5. **Simultaneously update all cells** using the original board state.
6. **Clip at boundaries** (e.g., no right neighbor for right-edge cells).

## Verification
- Confirm the clicked cell's value was toggled via `toggle-cell`.
- Validate neighbor interactions match the glyph's documented rules.
- Ensure all updates use the original board state for consistency.

## Constraints / Guardrails
- **No neighbor interactions** for g2/g3 beyond the toggled cell.
- **Right neighbor only** for g1 (no left/up/down neighbors).
- **Boundary clipping** prevents out-of-range updates.
- **No chained clicks** or delayed effects.

## Output
- The clicked cell's value is flipped (0 ↔ 1).
- Glyph-specific neighbor updates applied as per rules.
