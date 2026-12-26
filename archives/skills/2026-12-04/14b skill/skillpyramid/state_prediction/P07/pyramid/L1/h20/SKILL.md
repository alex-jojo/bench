---
name: state-prediction-p07-h20
description: |
  Skill for Instance P07: Glyph Transition Rules
---

# Skill for Instance P07: Glyph Transition Rules

## Glyph g1
**Rule**: Clicking a g1 cell toggles its own value (0 ↔ 1) regardless of its initial state.  
**Evidence**:  
- **Step 2**: Clicking I (g1, initial value 0) toggled it to 1.  
- **Step 3**: Clicking C (g1, initial value 1) toggled it to 0.  
- **Step 5**: Clicking C (g1, initial value 0) toggled it to 1.  
- **Step 6**: Clicking G (g1, initial value 0) toggled it to 1.  
**Application**: [reuse skill: cell-self-toggle | when: clicked cell is g1 | provides: toggle cell's value].  

## Glyph g2
**Rule**: When a g2 cell is clicked and its initial value is **1**, it toggles itself and the cell to its **right** (if within bounds).  
**Evidence**:  
- **Step 1**: Clicking H (g2, initial value 1) toggled H (0) and I (0).  
- **Step 7**: Clicking F (g2, initial value 1) toggled F (0) (no right neighbor, so no change to I).  
**Uncertainty**: No evidence for g2 cells with initial value 0.  
**Application**: [reuse skill: cell-self-toggle | when: clicked g2 cell is 1 | provides: toggle cell's value], then toggle the cell to the right (if it exists).  

## Glyph g3
**Rule**: When a g3 cell is clicked and its initial value is **0**, it toggles itself.  
**Evidence**:  
- **Step 4**: Clicking D (g3, initial value 0) toggled it to 1.  
**Uncertainty**: No evidence for g3 cells with initial value 1.  
**Application**: [reuse skill: cell-self-toggle | when: clicked g3 cell is 0 | provides: toggle cell's value].  

### Summary of Unresolved Cases
- **g2**: No observed behavior for g2 cells with initial value 0.  
- **g3**: No observed behavior for g3 cells with initial value 1.  
**Note**: Rules are derived from observed transitions and must be applied with caution in untested scenarios.
