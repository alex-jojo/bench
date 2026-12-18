---
name: state-prediction-p01-h05
description: |
  Skill for P01: Board Transition Rules with reused toggle operation
---

# Skill for P01: Board Transition Rules

## Purpose
Applies board transition rules for glyphs g1, g2, and g3. Uses a shared toggle operation for g1/g2 cells and handles g3 rules separately.

## When to Use
- When applying transition rules to a 3x3 board with glyphs g1, g2, and g3
- For base cell value toggling before applying glyph-specific neighbor rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **For g1/g2**: [reuse skill: toggle-clicked-cell | when: cell is g1 or g2 | provides: value toggle]  
   - Toggle clicked cell's value (0↔1) without affecting neighbors  
2. **For g3**: No defined rule; cannot predict behavior  
3. **Boundary Handling**: Clip at board boundaries, keep other cells unchanged  
4. **Simultaneous Update**: Apply all changes using the original board state  

## Verification
- Confirm g1/g2 cells have toggled values  
- Ensure g3 cells remain unchanged (no rule defined)  
- Verify no unintended neighbor effects for g1/g2  

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is modified for g1/g2  
- **Boundary handling**: Cells at edges have no additional constraints  
- **Glyph specificity**: g3's neighbor rules are handled in separate skills  
- **State preservation**: All changes are applied simultaneously using original state  

## Output
- g1/g2 cells: Value flipped (0↔1)  
- g3 cells: No change (undefined behavior)  
- All other cells: Unmodified
