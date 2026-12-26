---
name: state-prediction-p01-h04
description: |
  Transition Rules for Glyphs g1, g2, and g3 with cell toggle reuse
---

# Transition Rules for Glyphs g1, g2, and g3

## Purpose
Define glyph-specific cell transition rules using a shared cell toggle operation, with distinct neighbor interaction patterns for each glyph.

## When to Use
When applying transition rules to cells with glyphs g1, g2, or g3, based on their pre-click state and position.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3)
- The clicked cell's current state (0 or 1)
- The original board state for simultaneous updates

## Workflow
1. **For g1:**  
   [reuse skill: cell-toggle-rule | when: g1 cell clicked | provides: cell toggle without neighbor effects]  
   Toggle the clicked cell (regardless of its value), with no neighboring cells affected.  

2. **For g2:**  
   [reuse skill: cell-toggle-rule | when: g2 cell clicked | provides: cell toggle without neighbor effects]  
   Toggle the clicked cell first. If the cell was **1** before the click, also toggle the cell to the right (if it exists).  

3. **For g3:**  
   [reuse skill: cell-toggle-rule | when: g3 cell clicked | provides: cell toggle without neighbor effects]  
   Toggle the clicked cell (regardless of its value), with no neighboring cells affected.  

## Verification
- Confirm the clicked cell's value has flipped (0 → 1 or 1 → 0)  
- For g2, verify the cell to the right is toggled only when the original cell was **1**  
- Ensure all changes are applied simultaneously using the original board state  

## Constraints / Guardrails
- **Boundary behavior:** If a click is on the rightmost column, the "cell to the right" does not exist. In such cases, only the clicked cell is toggled.  
- **State independence:** The toggle applies regardless of the cell's initial value (0 or 1).  
- **No chained interactions:** All changes are applied simultaneously; no subsequent clicks are triggered.  

## Output
- The clicked cell's value is inverted (0 ↔ 1)  
- Additional right neighbor toggle for g2 cells that were **1** before the click  
- All other cells remain unchanged
