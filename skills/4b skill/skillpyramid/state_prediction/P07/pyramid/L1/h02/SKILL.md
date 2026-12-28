---
name: state-prediction-p07-h02
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Defines transition rules for clicking cells with glyphs g1, g2, and g3, with a focus on reusable base operations.

## When to Use  
When a cell with glyph g1, g2, or g3 is clicked, and the state transition needs to be determined.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Original board state for neighbor checks.

## Workflow  
1. For g1 and g2:  
   [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell toggle without neighbor changes]  
   - Toggles the clicked cell's value (0↔1) and leaves all neighbors unchanged.  
2. For g3:  
   - No rules can be inferred from the provided trajectory. Further observations are required to determine the transition behavior.

## Verification  
Confirm the clicked cell's state flips (0↔1) for g1 and g2, with no neighbor modifications. For g3, verify if additional rules emerge from new observations.

## Constraints / Guardrails  
- Applies to g1 and g2 via base-cell-flip.  
- g3 rules remain unresolved.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
Clicked cell's value flipped (0↔1) for g1 and g2, with no changes to neighbors. For g3, output remains unresolved until further data is available.
