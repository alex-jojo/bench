---
name: state-prediction-p11-h12
description: |
  Skill: Transition Rules for Glyphs g1, g2, g3 with atomic toggle reuse
---

# Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific transition rules based on the clicked cell's value, using the core toggle-clicked-cell operation as the base mechanism.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- For tasks requiring glyph-specific behavior on top of the base toggle operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The exact neighbor stencil definitions (e.g., "down", "down_right")

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked button (e.g., g1, g2, g3).  
2. **Check Clicked Cell Value**:  
   - If **0**, [reuse skill: toggle-clicked-cell | when: 0 | provides: flip]  
   - If **1**, [reuse skill: toggle-clicked-cell | when: 1 | provides: flip]  
3. **Apply Neighbor Rules**:  
   - For **g1**, if clicked as 1, flip the **down neighbor**.  
   - For **g2** and **g3**, no neighbor changes.  
4. **Boundary Handling**: Clip at board edges (e.g., no down neighbor for row 3 cells).  

## Verification
- Confirm the clicked cell's value has flipped  
- Ensure no neighboring cells have been modified unless specified by glyph rules  
- Validate that edge cells do not attempt to access out-of-bounds neighbors  

## Constraints / Guardrails
- No neighbor interactions are allowed unless explicitly defined by glyph rules  
- Must use the original board state for all updates  
- Applies only to glyphs g1, g2, g3  

## Output
- The clicked cell's value is flipped (0↔1)  
- Neighboring cells are modified according to glyph-specific rules if applicable  
- All other cells remain unchanged
