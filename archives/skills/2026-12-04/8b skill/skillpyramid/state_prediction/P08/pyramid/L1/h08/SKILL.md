---
name: state-prediction-p08-h08
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 using toggle-cell-value
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Apply glyph-specific toggle rules by reusing the base cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized layer over the base toggle operation

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3)

## Workflow
1. **Identify Glyph Type**: Determine if the clicked cell is g1, g2, or g3
2. **Check Cell Value**:
   - For g1/g2: If the cell is 0, proceed to toggle
   - For g3: Always proceed to toggle
3. **Execute Toggle**:
   ```text
   [reuse skill: toggle-cell-value | when: cell value matches glyph rule | provides: value inversion]
   ```
4. **Boundary Handling**: Assume no wrap-around unless observed
5. **Neighbor Interaction**: No changes to neighboring cells

## Verification
- Confirm the clicked cell's value has flipped according to glyph-specific rules
- Ensure no other cells were modified
- Validate boundary behavior matches observed trajectory

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs
- Maintains original behavior for g1/g2 when cell is 0
- Preserves g3's unconditional toggle behavior
- Does not affect neighboring cells

## Output
The clicked cell's value is inverted according to its glyph's specific rule
