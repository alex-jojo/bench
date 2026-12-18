---
name: state-prediction-p01-h17
description: |
  Skill for P01: Transition Rules for Glyphs g1, g2, g3 with base toggle operation
---

# Skill for P01: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules using a shared toggle operation for cell value flipping. 

## When to Use
- When handling clicks on cells with glyphs g1, g2, or g3
- As a composite skill combining base toggle with glyph-specific logic

## Inputs / Expected Context
- The clicked cell's identifier (e.g., A, B, C)
- The cell's original value (0 or 1) before the click
- The board state prior to the click
- Glyph type of the clicked cell (g1, g2, or g3)

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Toggle Value**: [reuse skill: toggle-clicked-cell | when: cell clicked | provides: base toggle]  
3. **Boundary Handling**: No additional changes occur for edge cells.  
4. **Neighbor Changes**:  
   - For **g1**: No neighbor interactions (see separate rules)  
   - For **g2**: No neighbor interactions (see separate rules)  
   - For **g3**: Apply neighbor rules as defined in separate skills  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- Ensure no other cells have been modified  
- Validate glyph-specific neighbor rules are applied as defined  

## Constraints / Guardrails
- **No neighbor interactions**: Only the clicked cell is directly affected  
- **Boundary handling**: Cells at edges have no additional constraints  
- **No chaining**: Changes are applied simultaneously using the original state  
- **Glyph specificity**: Neighbor rules must be handled by dedicated skills  

## Output
- The clicked cell's value is flipped (0 ↔ 1)  
- Glyph-specific neighbor rules are applied as defined in separate skills  
- All other cells remain unchanged
