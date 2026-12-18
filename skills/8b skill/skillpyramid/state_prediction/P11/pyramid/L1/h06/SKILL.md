---
name: state-prediction-p11-h06
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with reusable toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells. Handles neighbor interactions based on glyph type.

## When to Use
- When applying transition rules for g1, g2, or g3 glyphs
- After identifying the clicked cell's glyph and value

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- Reuse of [reuse skill: toggle-clicked-cell | when: base toggle | provides: cell value flip]

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3)
2. **Check Value**: Note the original value (0 or 1) of the clicked cell
3. **Apply Base Toggle**: [reuse skill: toggle-clicked-cell | when: base toggle | provides: cell value flip]
4. **Handle Glyph-Specific Rules**:
   - **g1/g2**: No additional actions required
   - **g3**: If the clicked cell was 0, toggle its right neighbor (if within bounds)
5. **Simultaneous Update**: Apply all changes based on the original board state

## Verification
- Confirm the clicked cell's value has flipped via [reuse skill: toggle-clicked-cell]
- Ensure no neighboring cells were modified unless specified for g3
- Validate g3-specific neighbor toggles when original value was 0

## Constraints / Guardrails
- Must use [reuse skill: toggle-clicked-cell] for base toggle operation
- Neighbor interactions are only allowed for g3
- Must use the original board state for all updates
- Applies to all glyphs (g1, g2, g3) with glyph-specific extensions

## Output
- The clicked cell's value is flipped (0↔1) via [reuse skill: toggle-clicked-cell]
- g3 cells with original value 0 toggle their right neighbor (if within bounds)
- All other cells remain unchanged
