---
name: state-prediction-p12-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific state transition rules for a 3x3 grid, delegating universal cell-flip operations to a base skill.

## When to Use
- When applying glyph-specific state transitions for a 3x3 grid.
- As a specialized rule set built on a universal cell-flip base.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)
- Original board state for neighbor calculations

## Workflow
1. **Click a button**: Identify its glyph (g1/g2/g3).  
2. **Delegate cell flip**: [reuse skill: cell-flip-base | when: a cell is clicked | provides: flipped clicked cell]  
3. **Apply glyph-specific neighbor rules**:  
   - **g1**: If the clicked cell was 0, set the down neighbor to 0 (if within bounds). If the cell was 1, set the down neighbor to 1 (if within bounds).  
   - **g2**: If the clicked cell was 1, flip left and right neighbors. If the cell was 0, no neighbors are changed.  
   - **g3**: No neighbors are affected.  
4. **Apply changes simultaneously** using the original board state.  

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1) via cell-flip-base.  
- Verify neighbor states match glyph-specific rules.  
- Ensure boundary conditions (out-of-bounds neighbors) are ignored.  

## Constraints / Guardrails
- This skill delegates universal cell-flip operations to cell-flip-base.  
- Glyph-specific neighbor rules must be consistent with the problem's boundary and stencil rules.  
- Boundary conditions (out-of-bounds neighbors) are ignored per the problem's constraints.  

## Output
- Clicked cell's value flipped (0 ↔ 1) via cell-flip-base.  
- Neighbor states modified according to glyph-specific rules.  
- All changes applied simultaneously using the original board state.
