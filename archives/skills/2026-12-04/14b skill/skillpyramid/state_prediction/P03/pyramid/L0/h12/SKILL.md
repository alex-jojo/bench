---
name: state-prediction-p03-h12
description: |
  Skill: Transition Rules for Glyphs in Instance P03
---

# Skill: Transition Rules for Glyphs in Instance P03

## Glyph g1
**Rule**: Clicking a cell with glyph g1 toggles its value (0 ↔ 1), with no effect on neighboring cells.  
**Evidence**:  
- Step 2: Clicking I (g1, value 1) changes it to 0. No other cells change.  
- Step 3: Clicking B (g1, value 0) changes it to 1. No other cells change.  
**Application**: When a g1 cell is clicked, its value is flipped. Neighboring cells remain unchanged.  

---

## Glyph g2
**Rule**: Clicking a cell with glyph g2 toggles its value (0 ↔ 1), with no effect on neighboring cells.  
**Evidence**:  
- Step 1: Clicking A (g2, value 0) changes it to 1. No other cells change.  
- Step 4: Clicking A (g2, value 1) changes it to 0. No other cells change.  
**Application**: When a g2 cell is clicked, its value is flipped. Neighboring cells remain unchanged.  

---

## Glyph g3
**Rule**: Clicking a cell with glyph g3 toggles its value (0 ↔ 1) and also toggles the cell two columns to the right (if within bounds).  
**Evidence**:  
- Step 5: Clicking D (g3, value 0) changes it to 1. Cell F (two columns to the right) also toggles from 0 to 1. No other cells change.  
**Uncertainty**: Only one observed example. The rule may involve toggling the cell and its immediate right neighbor (E), but the observed change to F (two columns right) contradicts this. Alternative explanations (e.g., toggling diagonals or rows) are not supported by the data.  
**Application**: When a g3 cell is clicked, toggle the cell and the cell two columns to the right (if within bounds).  

---

### Summary
- **g1** and **g2** follow a simple toggle rule with no neighbor effects.  
- **g3** toggles the cell and a distant neighbor (F in the example), but this rule requires further validation.  
- The skill applies to the observed trajectory and may generalize to other boards, but the g3 rule remains partially untested.
