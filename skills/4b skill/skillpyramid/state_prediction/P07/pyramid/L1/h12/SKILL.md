---
name: state-prediction-p07-h12
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

# State-Transition Rules for Glyphs g1, g2, and g3

## Purpose  
Applies specific state-transition rules for glyphs g1, g2, and g3, with delegated base cell-flip operations for consistent behavior.

## When to Use  
Any glyph (g1/g2/g3) is clicked, and the cell's state needs to be updated according to glyph-specific rules.

## Inputs / Expected Context  
- Clicked cell's glyph (g1/g2/g3).  
- Clicked cell's original value (0 or 1).  
- Adjacent cells' original values (for g2 rules).

## Workflow  
1. **For g1**: [reuse skill: base-cell-flip | when: clicking g1 | provides: flip clicked cell].  
2. **For g2**: [reuse skill: base-cell-flip | when: clicking g2 | provides: flip clicked cell]. Apply neighbor effects based on original values (right and down neighbors).  
3. **For g3**: [reuse skill: base-cell-flip | when: clicking g3 | provides: flip clicked cell].  

## Verification  
Confirm:  
- g1: Clicked cell flips (0 ↔ 1) without neighbor effects.  
- g2: Clicked cell flips (0 ↔ 1) and right/down neighbors flip (0 ↔ 1) when value is 0.  
- g3: Clicked cell flips (0 ↔ 1) with neighbor effects as per position.  

## Constraints / Guardrails  
- Base-cell-flip applies to all glyphs (g1/g2/g3) for core toggling.  
- g2 rules include neighbor effects only when value is 0.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output  
State transitions per glyph rules, with base-cell-flip delegating core toggling operations.
