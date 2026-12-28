---
name: state-prediction-p10-h05
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Define state transitions for glyphs g1, g2, and g3, delegating core cell-flip operations to a reusable skill.

## When to Use  
- When applying state transitions for glyphs g1, g2, or g3.  
- When neighbor effects are defined by the glyph's specific rules.  

## Inputs / Expected Context  
- The clicked cell's glyph (g1, g2, or g3).  
- The cell's original value (0 or 1).  
- The original state of neighboring cells (for stencil-defined effects).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. [reuse skill: cell-flip-operation | when: glyph is g1/g2/g3 | provides: cell flip and neighbor effects based on glyph]  
4. **Update the board** using the original state before the click.  

## Verification  
- Confirm the cell's value has flipped (0↔1).  
- Verify neighbor changes match the glyph's defined rules.  

## Constraints / Guardrails  
- Only apply flip rules to cells with defined glyphs (g1, g2, g3).  
- Clip at board boundaries; ignore out-of-bounds neighbors.  
- Use the original board state for all calculations.  

## Output  
- The clicked cell's value flipped (0↔1).  
- Neighbor values updated according to the glyph's rules.

### **Unresolved Cases**
- **Glyph g1/g2**: No evidence for behavior when the clicked cell is `0` (original value 0).  
- **Glyph g3**: Inconsistent behavior observed (e.g., right neighbor flips in Step 5 but not in Step 2). Further observations are needed to confirm the rule.
