---
name: state-prediction-p01-h20
description: |
  Skill for P01: Transition Rules for Glyphs g1, g2, and g3 with reused toggle operation
---

# Skill for P01: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules for g1, g2, and g3 cells, using a reusable toggle operation for base cell flips.

## When to Use
- When handling cell transitions in the P01 instance
- After applying the base toggle operation via [reuse skill: toggle-clicked-cell | when: cell clicked | provides: value flip]

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- Original board state for simultaneous updates

## Workflow
1. **For g1/g2 cells**:  
   [reuse skill: toggle-clicked-cell | when: g1/g2 clicked | provides: value flip]  
   - Clicking toggles the cell's value (0↔1) without neighbor effects  

2. **For g3 cells**:  
   [reuse skill: toggle-clicked-cell | when: g3 clicked | provides: value flip]  
   - Clicking toggles the cell's value (0↔1)  
   - Additionally toggles the cell two columns to the right (if within bounds)  

3. **Boundary Handling**:  
   - For g3 cells in column 3, skip the "two columns to the right" effect  

## Verification
- Confirm the clicked cell's value has flipped  
- Ensure g3 cells correctly toggle their target neighbor (if applicable)  
- Validate no unintended side effects from reused toggle operation  

## Constraints / Guardrails
- **No neighbor effects**: Base toggle only affects clicked cell  
- **Boundary handling**: Cells at edges respect column limits  
- **Glyph specificity**: g3's neighbor rules are explicitly handled after base toggle  

## Output
- Clicked cell's value flipped (0↔1)  
- g3 cells may additionally toggle a target neighbor (if valid)  
- All changes applied simultaneously using original board state
