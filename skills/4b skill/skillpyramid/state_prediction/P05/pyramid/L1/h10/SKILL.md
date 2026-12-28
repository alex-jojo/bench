---
name: state-prediction-p05-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Provides a reusable framework for applying glyph-specific state transitions, including cell flips and neighbor modifications based on the glyph type and the clicked cell's original value.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To determine the resulting state of the clicked cell and its neighbors.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph clicked | provides: state-transition rules for g1, g2, g3]  
4. **Simultaneously update** all cells based on the original board state.

## Verification
- Confirm that the clicked cell flips as expected (0↔1).  
- Verify that neighbor changes (e.g., down or right neighbors) follow the glyph-specific rules.  
- Ensure no unintended side effects or boundary violations (e.g., out-of-bounds neighbors).

## Constraints / Guardrails
- Only apply neighbor changes if the neighbor exists (clip at board boundaries).  
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.  
- Do not chain clicks or modify cells beyond the defined rules.

## Output
- The updated state of the clicked cell and its neighbors after applying the glyph-specific rules.
