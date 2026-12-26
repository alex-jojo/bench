---
name: state-prediction-p07-h04
description: |
  Skill: Board Transition Rules for Glyphs g1, g2, g3 with Toggle Reuse
---

# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific rules for g1, g2, and g3 cells using a shared toggle operation to flip the clicked cell's state (0 ↔ 1).

## When to Use
- When handling transitions for g1, g2, or g3 cells
- As a glyph-specific rule layer over the foundational toggle operation

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1, g2, or g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** of the cell (0 or 1).  
3. [reuse skill: toggle-cell-state | when: cell clicked | provides: state inversion]  
4. **Apply glyph-specific neighbor rules** based on the glyph type (g1/g2/g3) using the original board state.  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)
- Ensure no neighboring cells were modified
- Validate the toggle aligns with the glyph's documented behavior

## Constraints / Guardrails
- Only affects the clicked cell
- Does not handle neighbor interactions
- Assumes valid cell identifier (A-I)
- Applies changes based on pre-click state
- Glyph-specific rules must be explicitly defined in the skill's context

## Output
- Updated cell state (0 ↔ 1) for the clicked cell
- Maintains glyph-specific behavior through contextual rules
