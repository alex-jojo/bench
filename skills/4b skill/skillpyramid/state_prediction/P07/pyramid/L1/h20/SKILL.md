---
name: state-prediction-p07-h20
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 with base-cell-flip reuse
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies base-cell-flip for g1 and g3, and retains g2's conditional rule for state transitions.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be toggled or modified based on glyph type.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Right neighbor's original value (for g2).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check its state** (0 or 1) before the click.  
3. **Apply the rule**:  
   - **g1**:  
     [reuse skill: base-cell-flip | when: any glyph | provides: cell flip]  
   - **g2**:  
     - If the cell is **1**, flip it and the **right neighbor** (use base-cell-flip for cell, manually apply neighbor flip).  
     - If the cell is **0**, no change.  
   - **g3**:  
     [reuse skill: base-cell-flip | when: any glyph | provides: cell flip]  
4. **Update the board** using the original state (no chained clicks).  
5. **Verify** that changes match observed transitions.  

## Verification  
Confirm:  
- g1/g3 cells flip (0 ↔ 1) with no neighbor changes.  
- g2 cells flip and affect right neighbor only when cell was 1.  

## Constraints / Guardrails  
- Base-cell-flip applies to all glyphs (g1/g2/g3).  
- g2's right neighbor flip is manual, not delegated.  
- Boundary checks: Clip at edges, but neighbors are unaffected.  

## Output  
- g1/g3: Clicked cell flipped (0 ↔ 1), no neighbors changed.  
- g2: Cell flipped and right neighbor flipped if cell was 1.
