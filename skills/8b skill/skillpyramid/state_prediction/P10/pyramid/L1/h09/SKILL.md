---
name: state-prediction-p10-h09
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with Toggle Reuse
---

# Skill: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a reusable toggle operation for clicked cells.

## When to Use
- When handling state transitions for glyphs g1, g2, g3
- As a specialized skill with reusable toggle foundation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **For g1**: Check if the clicked cell is 0. If yes, [reuse skill: toggle-clicked-cell | when: clicked cell is 0 | provides: toggle].  
2. **For g2**: [reuse skill: toggle-clicked-cell | when: any value | provides: toggle].  
3. **For g3**: If the clicked cell is 1, [reuse skill: toggle-clicked-cell | when: value is 1 | provides: toggle] and apply left neighbor effect as defined.  
4. **Boundary Handling**: Neighbors outside the board are ignored.

## Verification
- Confirm the clicked cell's value has been toggled when conditions are met
- Ensure neighbor effects are applied for g3 when required
- Validate no unintended modifications to other cells

## Constraints / Guardrails
- Only applies to glyphs g1, g2, g3
- Neighbor effects for g3 are handled explicitly
- Assumes no chained effects or dependencies beyond stated rules

## Output
The updated board state with glyph-specific transitions applied
