---
name: state-prediction-p07-h09
description: |
  Implements button click transition rules for glyph-based cell toggling.
---

# Skill: Button Click Transition Rules

## Supported Rules
Each glyph (g1, g2, g3) follows the same rule: **clicking a cell flips its state (0 ↔ 1)**. This behavior is implemented via [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell flip].

## Evidence
- **Step 1**: Clicking `F` (g2, 0) → flips to 1.  
- **Step 2**: Clicking `B` (g3, 1) → flips to 0.  
- **Step 3**: Clicking `A` (g2, 1) → flips to 0.  
- **Step 4**: Clicking `D` (g3, 0) → flips to 1.  
- **Step 5**: Clicking `C` (g1, 1) → flips to 0.  

In all cases, the clicked cell's state toggles, and no neighbors change. This confirms the rule applies universally to all glyphs.

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check its current state** (0 or 1).  
3. [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell flip]  
4. **No neighbors are modified**.  

## Unresolved Cases
- The problem states that the same glyph may have different effects based on the clicked cell's state. However, the observed trajectory shows no variation in behavior for g1, g2, or g3. This suggests the rule is consistent, but further evidence could clarify if boundary conditions or other factors alter this.  
- The rule does not account for neighbor interactions, which may be relevant in other scenarios not tested here.  

## Terminal Reward
The goal is achieved when the board matches the target state (`001111001`). The trajectory successfully reaches this state by flipping cells in sequence, confirming the rule's validity for the given goal.

## Workflow
1. Identify the clicked cell's glyph.  
2. Check its current state.  
3. [reuse skill: base-cell-flip | when: any glyph clicked | provides: cell flip]  
4. No neighbors are modified.  

## Verification
Confirm the clicked cell's state flips (0 ↔ 1) and no neighbors are modified.  

## Constraints / Guardrails
- Applies to all glyphs (g1/g2/g3).  
- No neighbor interactions.  
- Boundary checks: Clip at board edges, but neighbors are unaffected.  

## Output
Clicked cell's value flipped (0 ↔ 1), with no changes to neighbors.
