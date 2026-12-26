---
name: state-prediction-p05-h01
description: |
  Skill for Transition Rules of Glyphs g1, g2, g3 with g2 toggling delegated to a shared skill
---

# Skill for Transition Rules of Glyphs g1, g2, g3

## Purpose
Apply transition rules for glyphs g1, g2, and g3, with g2 toggling handled by a reusable component.

## When to Use
- When resolving state transitions for glyphs g1, g2, or g3 in a 3x3 grid.
- Specifically, when a g2 cell is clicked (A, C, G) regardless of its state.

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- The grid's current configuration for boundary and neighbor checks.

## Workflow
1. **For g1 cells**:  
   - If state is 0, flip the cell itself.  
   - If state is 1, flip the cell itself and the cell directly below (if within bounds).  

2. **For g2 cells**:  
   [reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggle g2 cell state]  

3. **For g3 cells**:  
   - If state is 1, flip the cell itself and the cell directly to the right (if within bounds).  
   - If state is 0, no action is taken (rule unconfirmed).  

## Verification
- Confirm g1 cells flip correctly (self or self + below).  
- Confirm g2 cells toggle state without affecting neighbors.  
- Confirm g3 cells flip self + right (if valid) when state is 1.  

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs.  
- g2 toggling is strictly delegated to the shared skill.  
- No chained interactions or delayed effects.  
- Boundary checks prevent out-of-range modifications.  

## Output
- Updated grid state with applied transitions for g1, g2, and g3 cells.
