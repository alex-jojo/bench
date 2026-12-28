---
name: state-prediction-p07-h17
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies base-cell-flip for core cell toggling and extends with glyph-specific neighbor effects.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled with optional neighbor interactions.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Neighbor states (if applicable).

## Workflow  
1. **For g1**:  
   - [reuse skill: base-cell-flip | when: any g1 click | provides: cell flip]  
   - No neighbors are affected.  

2. **For g2**:  
   - [reuse skill: base-cell-flip | when: any g2 click | provides: cell flip]  
   - If the clicked cell is **0**, the **right neighbor** flips if it is **1**.  
   - If the clicked cell is **1**, the **right neighbor** flips if it is **0**.  

3. **For g3**:  
   - [reuse skill: base-cell-flip | when: any g3 click | provides: cell flip]  
   - If the clicked cell is **1**, the **left neighbor** flips if it is **0**.  
   - If the clicked cell is **1**, the **right neighbor** flips if it is **1**.  

## Verification  
Confirm the clicked cell's state flips (0 ↔ 1) via base-cell-flip and verify neighbor interactions per glyph-specific rules.

## Constraints / Guardrails  
- Base-cell-flip applies uniformly to all glyphs.  
- Neighbor effects are glyph-specific and depend on original states.  
- Boundary checks: Clip at board edges, but neighbors are unaffected by base-cell-flip.  

## Output  
Clicked cell's value flipped (0 ↔ 1) via base-cell-flip, with optional neighbor changes based on glyph and original states.
