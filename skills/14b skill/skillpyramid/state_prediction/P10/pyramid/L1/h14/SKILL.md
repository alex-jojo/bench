---
name: state-prediction-p10-h14
description: |
  Skill for Instance P10 with shared toggle operation
---

# Skill for Instance P10

## Purpose
Apply glyph-specific toggle rules for Instance P10, leveraging a shared atomic toggle operation for core cell flipping.

## When to Use
When executing state transitions for Instance P10's board, following glyph-specific rules that may involve neighbor interactions.

## Inputs / Expected Context
- A 3x3 board state with cells labeled 0 or 1
- A clicked cell identified by position (row, column) and glyph type (g1, g2, g3)
- Pre-click board state for value checks

## Workflow
1. Identify the clicked cell's original value (0 or 1) from the pre-click board state.
2. For glyph-specific rules:
   - **g1**: 
     - If value is 0: 
       - [reuse skill: toggle-clicked-cell-value | when: cell value is 0 | provides: flip clicked cell] 
       - Flip the right neighbor (if it exists)
     - If value is 1: 
       - [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: flip clicked cell]
       - Flip the right neighbor (if it exists)
   - **g2**: 
     - If value is 1: 
       - [reuse skill: toggle-clicked-cell-value | when: cell value is 1 | provides: flip clicked cell]
       - Flip the right neighbor (if it exists)
     - If value is 0: 
       - [reuse skill: toggle-clicked-cell-value | when: cell value is 0 | provides: flip clicked cell]
   - **g3**: 
     - Always: 
       - [reuse skill: toggle-clicked-cell-value | when: any value | provides: flip clicked cell]
3. Apply all changes simultaneously using the original board state.
4. Clip at board boundaries and leave unaffected cells unchanged.

## Verification
- Confirm the clicked cell's value was toggled via the shared operation
- Verify neighbor interactions (if any) match glyph-specific rules
- Ensure no unintended changes to other cells

## Constraints / Guardrails
- Neighbor interactions are glyph-specific and not handled by the shared skill
- Only applies to Instance P10's observed behavior patterns
- Does not handle unobserved cases (e.g., g1 value 0 flipping only itself)

## Output
- Updated board state following Instance P10's glyph-specific toggle rules
- Only the clicked cell and potentially its right neighbor modified
