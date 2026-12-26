---
name: state-prediction-p08-h06
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with base toggle operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules using a reusable base toggle operation for all cells.

## When to Use
- When handling transition rules for glyphs g1, g2, or g3
- As a specialized skill for glyph-specific behavior

## Inputs / Expected Context
- The cell's current value (0 or 1) before the click
- The cell's position on the 3x3 grid
- The glyph type (g1, g2, or g3)

## Workflow
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before clicking:  
   - If **g1** or **g2**, [reuse skill: toggle-cell-value | when: glyph is g1 or g2 | provides: toggle cell value].  
   - If **g3**, first [reuse skill: toggle-cell-value | when: glyph is g3 | provides: toggle cell value], then toggle all adjacent cells (up, down, left, right).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** (e.g., cells on edges have fewer neighbors).  

## Verification
- Confirm the clicked cell's value has flipped for all glyphs.  
- Ensure adjacent cells are toggled for g3 as expected.  
- Validate no other cells were modified unintentionally.  

## Constraints / Guardrails
- Does not affect neighboring cells unless specified for g3.  
- Clips at board boundaries (no action taken for out-of-bounds cells).  
- Does not trigger chained clicks.  

## Output
- For g1/g2: The clicked cell's value is inverted (0 ↔ 1).  
- For g3: The clicked cell's value is inverted, and adjacent cells are also toggled.
