---
name: state-prediction-p05-h06
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3 (Reuses Shared Rules)
---

# State-Transition Rules for Glyphs g1, g2, g3 (Reused Version)

## Purpose  
Provides a reusable framework for applying glyph-specific state transitions, delegating to a shared skill for core rules.

## When to Use  
- When a cell with glyph g1, g2, or g3 is clicked.  
- To determine the resulting state of the clicked cell and its neighbors using shared rules.

## Inputs / Expected Context  
- The glyph of the clicked cell (g1, g2, or g3).  
- The original value of the clicked cell (0 or 1).  
- The original state of neighboring cells (if applicable).  

## Workflow  
[reuse skill: state-transition-rules-g1-g2-g3 | when: glyph type | provides: core state transition logic]

1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Delegate to shared rules** for glyph-specific transitions:  
   - Use the shared skill to apply flip logic and neighbor modifications based on glyph type.  
4. **Update all cells simultaneously** using the original board state.  

## Verification  
- Confirm that the clicked cell flips as expected (0↔1).  
- Verify that neighbor changes (e.g., down/right neighbors) follow the shared skill's rules.  
- Ensure no unintended side effects or boundary violations.  

## Constraints / Guardrails  
- Only apply neighbor changes if the neighbor exists (clip at board boundaries).  
- Rules are based on observed patterns; untested cases may require further refinement.  
- Do not chain clicks or modify cells beyond the shared skill's rules.  

## Output  
- The updated state of the clicked cell and its neighbors after applying the shared skill's rules.
