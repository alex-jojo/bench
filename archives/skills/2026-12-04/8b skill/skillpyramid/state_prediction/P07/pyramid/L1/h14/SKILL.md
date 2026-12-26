---
name: state-prediction-p07-h14
description: |
  Skill for Glyph Transition Rules with state toggle reuse
---

# Skill for Glyph Transition Rules

## Purpose
Applies glyph-specific state transition rules using a reusable cell toggle operation.

## When to Use
- When handling cell clicks with glyph-dependent behavior
- As a composition layer for state transition logic

## Inputs / Expected Context
- Cell identifier (A-I)
- Current state (0 or 1) of the cell before the click
- Glyph type (g1/g2/g3) of the clicked cell

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's state** (0 or 1) before the click.  
3. **Apply the glyph-specific rule:**  
   - **g1/g2**:  
     [reuse skill: toggle-cell-state | when: g1/g2 click | provides: state inversion]  
   - **g3**:  
     - If 0:  
       [reuse skill: toggle-cell-state | when: g3 0 click | provides: state inversion]  
       Toggle the cell to its left neighbor (if within bounds).  
     - If 1:  
       [reuse skill: toggle-cell-state | when: g3 1 click | provides: state inversion]  
4. **Simultaneously update all affected cells** using the original board state.

## Verification
- Confirm the clicked cell's value has changed (0 ↔ 1)  
- Ensure left neighbor is toggled only for g3 0 clicks  
- Validate no unintended side effects from reuse operations

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor (for g3 0)  
- Requires valid cell identifier (A-I)  
- Preserves original board state for simultaneous updates  
- Assumes proper glyph identification

## Output
- Updated cell state (0 ↔ 1) for the clicked cell  
- Optional left neighbor toggle for g3 0 clicks
