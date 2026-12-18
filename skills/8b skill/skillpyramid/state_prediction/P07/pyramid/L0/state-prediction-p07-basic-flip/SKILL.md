---
name: state-prediction-p07-basic-flip
description: |
  Toggles a clicked g1/g2 cell's value without modifying neighbors. Applies universally to both glyphs.
---

# Basic Flip Skill for g1/g2 Glyphs

## Purpose
Toggle the value of a clicked g1 or g2 cell without modifying neighbors. Applies universally to both glyphs.

## When to Use
- Clicking a button with glyph g1 or g2
- No neighbor interaction rules are needed
- The clicked cell's value is unknown (0 or 1)

## Inputs / Expected Context
- Button glyph (g1 or g2)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **[reuse skill: state-prediction-p07-basic-flip | when: glyph is g1/g2 | provides: cell flip]**
2. **Identify Glyph**: Confirm the clicked button has glyph g1 or g2
3. **Check Value**: Read the original value (0 or 1) of the clicked cell
4. **Flip Value**: Toggle the clicked cell (0 ↔ 1)
5. **Preserve Neighbors**: Leave all adjacent cells unchanged
6. **Apply Simultaneously**: Execute all changes using the original board state

## Verification
- Confirm the clicked cell's value is flipped
- Ensure no neighboring cells changed
- Validate the operation was applied using the pre-click board state

## Constraints / Guardrails
- Only applies to g1 and g2 glyphs (not g3)
- No neighbor interactions or boundary effects
- Requires explicit glyph confirmation before application

## Output
- Updated board state with the clicked g1/g2 cell flipped
- All other cells (including neighbors) remain unchanged
