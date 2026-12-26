---
name: state-prediction-p03-h05
description: |
  Skill for P03: Transition Rules for Glyphs g1, g2, g3 using toggle-cell-value
---

# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific value toggle rules for g1, g2, and g3 cells by delegating the core toggle operation to a reusable atomic skill.

## When to Use
- When handling transitions for g1, g2, or g3 glyphs in the 3x3 grid
- When the task requires glyph-specific value toggling without neighbor effects

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The cell's current value (0 or 1)
- The board state before the click

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Invoke Toggle Skill**:  
   ```text
   [reuse skill: toggle-cell-value | when: glyph is g1/g2/g3 | provides: value toggle]
   ```  
3. **Boundary Handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell  

## Verification
- Confirm the clicked cell's value has flipped (0 ↔ 1)
- Ensure no other cells have been modified
- Validate glyph-specific behavior matches documented rules

## Constraints / Guardrails
- **No neighbor effects**: This operation does not modify adjacent cells
- **Boundary handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are considered, but this skill only affects the clicked cell
- **State preservation**: All changes are applied based on the board state before the click

## Output
- The clicked cell's value is flipped (0 ↔ 1)
- All other cells remain unchanged
- Glyph-specific rules are enforced through the toggle operation
