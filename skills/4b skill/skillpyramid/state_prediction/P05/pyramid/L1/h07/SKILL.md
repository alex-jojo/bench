---
name: state-prediction-p05-h07
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3 (reuses core rules from shared skill)
---

# State-Transition Rules for Glyphs g1, g2, g3  

## Purpose  
Provides a reusable framework for applying glyph-specific state transitions, delegating core logic to a shared skill for consistency and efficiency.  

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- To determine the resulting state of the clicked cell and its neighbors.  

## Inputs / Expected Context  
- The glyph of the clicked cell (g1, g2, or g3).  
- The original value of the clicked cell (0 or 1).  
- The original state of neighboring cells (if applicable).  

## Workflow  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: core state transition logic]  
4. **Apply the shared skill's rules** for glyph-specific transitions:  
   - **g1**: 
     - If the cell is **0**, flip it to **1** and flip the **down neighbor** (if exists) to **1**.  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
   - **g2**: 
     - If the cell is **0**, flip it to **1** with no neighbor changes.  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
   - **g3**: 
     - If the cell is **0**, flip it to **1** and flip the **right neighbor** (if exists) to **1**.  
     - If the cell is **1**, flip it to **0** with no neighbor changes.  
5. **Update all cells simultaneously** using the original board state.  

## Verification  
- Confirm cell flips (0↔1) match expected values.  
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).  
- Ensure no boundary violations or unintended side effects.  

## Constraints / Guardrails  
- Clip at board boundaries for neighbor checks.  
- Only apply neighbor changes if the neighbor exists.  
- Rules are based on the shared skill's implementation; untested cases require refinement.  
- Do not chain clicks or modify cells beyond the defined rules.  

## Output  
- The updated state of the clicked cell and its neighbors after applying glyph-specific rules.
