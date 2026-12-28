---
name: state-prediction-p03-h08
description: |
  Implements state transitions for g1 and g3 glyphs using a shared cell-value-flip operation
---

# Skill Output with Cell Value Flip Reuse

## Purpose  
Leverage the shared cell-value-flip operation to handle state transitions for glyphs g1 and g3, with resolved behavior for g1 and conditional behavior for g3.

## When to Use  
- For glyph g1 cells: Toggle cell value (0 ↔ 1) regardless of current state.  
- For glyph g3 cells: Toggle cell value only if the cell is 1.  
- For glyph g2 cells: No defined behavior (resolves to shared flip operation).  

## Inputs / Expected Context  
- Clicked cell's glyph (g1, g3, or g2).  
- Clicked cell's original value (0 or 1).  

## Workflow  
1. **For g1 cells**:  
   [reuse skill: cell-value-flip | when: clicking a g1 cell | provides: flip the clicked cell's value].  
   - This handles all observed transitions for g1 cells.  

2. **For g3 cells**:  
   - Check if the clicked cell is 1.  
   [reuse skill: cell-value-flip | when: clicking a g3 cell and cell is 1 | provides: flip the clicked cell's value].  
   - This matches observed behavior for g3 cells when they are 1.  

3. **For g2 cells**:  
   - Delegate to shared flip operation (no conditional logic).  
   [reuse skill: cell-value-flip | when: clicking a g2 cell | provides: flip the clicked cell's value].  

## Verification  
- Confirm g1 cells toggle (0 ↔ 1) on click.  
- Confirm g3 cells flip only when value is 1.  
- Ensure g2 cells flip as per shared operation.  
- Verify no unintended neighbor changes.  

## Constraints / Guardrails  
- Applies to g1, g3, and g2 cells as per defined rules.  
- Assumes clicked cell is within board bounds.  
- Resolves g2 rules to shared flip operation.  

## Output  
- g1 cells: Value toggled (0 ↔ 1) on click.  
- g3 cells: Value toggled only if initially 1.  
- g2 cells: Value flipped via shared operation.
