---
name: state-prediction-p10-h20
description: |
  Skill that toggles the clicked cell's value using the shared toggle operation
---

# Skill: Toggle Clicked Cell with Glyph-Specific Rules

## Purpose
Toggle the clicked cell's state between 0 and 1 using the shared toggle operation, regardless of glyph or pre-click state. This skill retains glyph-specific rules for neighbor interactions while delegating the core toggle operation to a reusable skill.

## When to Use
- When a cell is clicked and needs its value flipped
- As part of glyph-specific rules for neighbor interactions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. [reuse skill: toggle-cell-value | when: cell is clicked | provides: toggle value]
2. **For g1**: Apply neighbor toggling rules if applicable (no evidence observed in trajectory)
3. **For g2**: Apply neighbor toggling rules if applicable (no evidence observed in trajectory)
4. **For g3**: Apply neighbor toggling rules if applicable (no evidence observed in trajectory)
5. Confirm the clicked cell's value has changed (0 ↔ 1)
6. Ensure neighboring cells remain unaffected

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure neighboring cells remain unaffected
- Validate glyph-specific neighbor rules (if applicable)

## Constraints / Guardrails
- Only affects the clicked cell
- Does not modify neighboring cells unless specified by glyph-specific rules
- Respects board boundaries (no wrap-around)
- Must be applied simultaneously with other cell changes
- Glyph-specific neighbor rules must be explicitly defined for each glyph type

## Output
The clicked cell's value is flipped (0 ↔ 1), with no changes to other cells unless specified by glyph-specific neighbor rules.
