---
name: state-prediction-p07-h16
description: |
  Skill for P07: Transition Rules for Glyphs g1, g2, g3 with reusable toggle operation
---

# Skill for P07: Transition Rules for Glyphs g1, g2, g3

## Purpose
Applies glyph-specific state transition rules using a reusable toggle operation for cell state inversion.

## When to Use
- When applying transition rules for glyphs g1, g2, and g3
- As a foundational skill for state prediction tasks

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1/g2/g3) for state-dependent behavior

## Workflow
1. **For g1**: [reuse skill: toggle-cell-state | when: clicking g1 | provides: toggle cell state]  
   - Clicking toggles the button itself (no neighbor effects)

2. **For g2**: [reuse skill: toggle-cell-state | when: clicking g2 | provides: toggle cell state]  
   - Clicking toggles the button itself (no neighbor effects)

3. **For g3**:  
   - **State 0**: [reuse skill: toggle-cell-state | when: clicking g3 (state 0) | provides: toggle cell state]  
     - Clicking toggles the button itself (no neighbor effects)  
   - **State 1**:  
     - [reuse skill: toggle-cell-state | when: clicking g3 (state 1) | provides: toggle cell state]  
     - Toggle adjacent cells (up/down/left/right)  
     - Example: Clicking D (g3, state 1) toggles D and E

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- For g3 state 1: Verify adjacent cells (up/down/left/right) are also toggled  
- Ensure no diagonal cells are modified  

## Constraints / Guardrails
- Only affects the clicked cell and its immediate neighbors for g3 state 1  
- Does not handle diagonal interactions  
- Assumes valid cell identifier (A-I)  
- Applies changes based on pre-click state  

## Output
- Updated cell state (0 ↔ 1) for the clicked cell  
- For g3 state 1: Additional toggles for adjacent cells (up/down/left/right)
