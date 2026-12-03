---
name: state-prediction-p10-h07
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with cell toggling base operation
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply glyph-specific transition rules based on a foundational cell toggle operation.

## When to Use
- When resolving state transitions for glyphs g1, g2, and g3
- After initializing the base cell toggle operation

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's position on the board (for boundary checks)
- The glyph type (g1, g2, or g3)

## Workflow
1. **For g1**:  
   [reuse skill: toggle-cell-value | when: clicking g1 cell | provides: toggle cell]  
   - Toggle the clicked cell's state (0→1 or 1→0)  
   - No adjacent effects  

2. **For g2**:  
   [reuse skill: toggle-cell-value | when: clicking g2 cell | provides: toggle cell]  
   - Toggle the clicked cell's state (0→1 or 1→0)  
   - Toggle the cell directly below it (if within bounds)  

3. **For g3**:  
   [reuse skill: toggle-cell-value | when: clicking g3 cell | provides: toggle cell]  
   - Toggle the clicked cell's state (0→1 or 1→0)  
   - Toggle the cell directly to the left (if within bounds)  

4. **Boundary Conditions**:  
   - If a cell is on the edge (e.g., A for g3), only toggle itself.  
   - If a cell has no neighbor in the specified direction (e.g., G for g2), only toggle itself.  

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- Ensure neighboring cells are toggled as per glyph-specific rules  
- Validate boundary conditions prevent unintended modifications  

## Constraints / Guardrails
- Only affects the clicked cell and its specified neighbors  
- Respects board boundaries (no wrap-around)  
- Must be applied simultaneously with other cell changes  
- Glyph-specific neighbor rules take precedence over general toggling  

## Output
The clicked cell's value is flipped (0 ↔ 1) with glyph-specific neighbor toggles applied as defined.
