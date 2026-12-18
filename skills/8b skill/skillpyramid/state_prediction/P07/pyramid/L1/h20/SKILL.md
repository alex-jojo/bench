---
name: state-prediction-p07-h20
description: |
  Skill for P07: Transition Rules for Glyphs g1, g2, g3 with basic-flip reuse
---

# Skill for P07: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a reusable basic-flip operation for g1/g2 cells, with additional neighbor logic for g2.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires glyph-specific transition rules
- The clicked cell's value is unknown (0 or 1)

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Check Value**: Read the original value (0 or 1) of the clicked cell
3. **Apply Base Flip**:
   - [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 | provides: cell flip]
   - Flip the clicked cell (0 ↔ 1) using basic-flip
4. **Handle Glyph-Specific Effects**:
   - **g1/g3**: No additional actions needed
   - **g2**: If original value was 1, flip the right neighbor (if it exists)
5. **Simultaneously Update**:
   - Apply all changes using the original board state
   - Preserve neighbor states as per rules

## Verification
- Confirm the clicked cell's value is flipped
- Ensure g1/g3 cells have no neighbor changes
- Validate g2 cells flip right neighbor when original value was 1
- Confirm all operations use the pre-click board state

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs
- g2's right neighbor flip is conditional on original value
- Requires explicit glyph confirmation before application
- Boundary cells cannot flip non-existent neighbors

## Output
- Updated board state with:
  - Flipped clicked g1/g2 cell
  - Optional right neighbor flip for g2 (if original value was 1)
  - Unchanged g3 cells and their neighbors
