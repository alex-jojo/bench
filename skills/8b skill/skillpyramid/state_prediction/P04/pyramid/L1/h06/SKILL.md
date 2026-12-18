---
name: state-prediction-p04-h06
description: |
  Skill for P04: Button Transition Rules with flipped cell reuse
---

# Skill for P04: Button Transition Rules

## Purpose
Applies glyph-specific transition rules for button clicks, reusing the atomic `flip-cell-value` operation for cell toggling.

## When to Use
When resolving button transitions in the P04 grid task, where glyphs g1, g2, and g3 have distinct interaction rules.

## Inputs / Expected Context
- The current state of the 3x3 grid (cells A-I).
- The clicked cell's glyph and value before the click.
- Neighbor cell positions (up, down, left, right, etc.).

## Workflow
1. **For g1**: [reuse skill: flip-cell-value | when: g1 click | provides: cell flip]  
   - Toggle the clicked g1 cell's value (0→1 or 1→0).  
2. **For g2**:  
   - [reuse skill: flip-cell-value | when: g2 click | provides: cell flip]  
   - If the clicked cell is **1**, toggle the cell to the right.  
   - If the clicked cell is **0**, toggle only the clicked cell.  
3. **For g3**: No rule can be determined from the given data.  

## Verification
- Confirm g1 cells toggle independently.  
- Verify g2 cells toggle themselves and/or their right neighbor based on their pre-click value.  
- Ensure g3 cells remain unchanged due to unresolved rules.  

## Constraints / Guardrails
- Only affects the clicked cell and its right neighbor (for g2).  
- Does not handle boundary cases for rightmost columns.  
- Assumes `flip-cell-value` is available for cell toggling.  

## Output
The grid state after applying glyph-specific rules using the `flip-cell-value` operation.
