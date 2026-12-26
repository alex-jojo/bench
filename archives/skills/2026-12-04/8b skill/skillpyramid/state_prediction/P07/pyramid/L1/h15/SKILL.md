---
name: state-prediction-p07-h15
description: |
  Applies glyph-specific state transitions using a shared toggle operation for consistent cell state inversion
---

# Skill for P07 Instance with Reusable Toggle

## Purpose
Applies glyph-specific state transitions using a shared toggle operation for consistent cell state inversion.

## When to Use
- When applying transition rules to P07 instance cells
- As a composite skill combining base toggle with glyph-specific logic

## Inputs / Expected Context
- Cell identifier (A-I)
- Current board state (0/1 values)
- Glyph type (g1/g2/g3) of the clicked cell

## Workflow
1. **For g2:**  
   [reuse skill: toggle-cell-state | when: clicking g2 cell | provides: toggle cell]  
   - Always toggle the clicked g2 cell

2. **For g3:**  
   [reuse skill: toggle-cell-state | when: clicking g3 cell | provides: toggle cell]  
   - If not leftmost column, toggle the cell to the left  
   - If leftmost column, only toggle the clicked cell

3. **For g1:**  
   - No applicable rule derived from this instance  

**Unresolved:** The g1 rule remains undetermined due to lack of observed clicks in the trajectory.

## Verification
- Confirm clicked cell's state has changed (0 ↔ 1)  
- Ensure only specified cells (self or left neighbor) are toggled  
- Validate no unintended neighbor modifications  

## Constraints / Guardrails
- Only affects explicitly targeted cells  
- Preserves original board state for simultaneous updates  
- Requires valid cell identifier (A-I)  
- Does not handle g1 glyph transitions  

## Output
- Updated board state with specified cell(s) toggled  
- Maintains original state for all other cells
