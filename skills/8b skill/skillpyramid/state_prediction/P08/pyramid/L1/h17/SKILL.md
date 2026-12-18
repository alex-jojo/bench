---
name: state-prediction-p08-h17
description: |
  Skill for P08: Transition Rules for Glyphs g1, g2, g3 with core toggle operation
---

# Skill for P08: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules for P08, using a core toggle operation for all glyphs.

## When to Use
- When handling glyph-specific transition rules for P08
- As a specialized skill for g1, g2, and g3 interactions

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph (g1, g2, or g3)
- The board state before the click
- [reuse skill: toggle-cell-value | when: clicked cell | provides: toggle]

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Apply Core Toggle**: [reuse skill: toggle-cell-value | when: clicked cell | provides: toggle] to flip the clicked cell's value.  
3. **Handle Glyph-Specific Effects**:  
   - For **g1**: Flip the clicked cell and its **down neighbor** (e.g., B → E).  
   - For **g2** or **g3**: No additional effects beyond the core toggle.  
4. **Boundary Handling**: If the clicked cell is on an edge, the down neighbor (for g1) or other neighbors (for other glyphs) are ignored if out of bounds.  
5. **Simultaneous Updates**: Apply all changes using the **original board state** before the click.  

## Verification
- Confirm the clicked cell's value has changed  
- Ensure neighboring cells remain unaffected unless specified by glyph rules  
- Validate boundary behavior for edge cells  

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbors  
- Does not modify neighboring cells unless explicitly required by glyph rules  
- Applies regardless of glyph type  
- Respects board boundaries (no changes for out-of-bounds neighbors)  

## Output
- The updated board state with the clicked cell's value flipped and glyph-specific effects applied
