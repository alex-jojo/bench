---
name: state-prediction-p03-h10
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggling
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Applies glyph-specific toggle rules to cells based on their value and glyph type, using a reusable cell toggle operation.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- When the task requires applying glyph-specific toggle logic

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1/g2/g3)
- The board state before the click

## Workflow
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3)
2. **Check the original value** of the clicked cell (0 or 1)
3. **Apply the glyph-specific rule**:  
   - **For g1**:  
     [reuse skill: toggle-cell-value | when: glyph is g1 | provides: toggle itself]  
   - **For g2**:  
     [reuse skill: toggle-cell-value | when: glyph is g2 | provides: toggle specific cell]  
   - **For g3**:  
     [reuse skill: toggle-cell-value | when: glyph is g3 | provides: toggle itself]  

4. **Clip at boundaries** (e.g., no changes for edge cells beyond the board)

## Verification
- Confirm the clicked cell's value has been toggled according to glyph-specific rules
- Ensure no unintended modifications to other cells

## Constraints / Guardrails
- **Glyph-specific behavior**: Rules vary by glyph type (g1/g2/g3)
- **State preservation**: All changes are applied based on the board state before the click
- **Boundary handling**: Edge cells follow standard clipping rules

## Output
- The clicked cell's value is toggled according to glyph-specific rules
- All other cells remain unchanged
