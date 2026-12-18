---
name: state-prediction-p04-h18
description: |
  Skill for P04 Instance with reused flip-cell-value operation
---

# Skill for P04 Instance

## Purpose
Applies glyph-specific transition rules to a 3x3 board with shared cell-flipping operations for g1/g2 cells.

## When to Use
When solving the P04 instance with 3x3 grid and glyph-based transition rules.

## Inputs / Expected Context
- Board state with 9 cells labeled A-I (rows 1-3, columns 1-3)
- Current cell values (0 or 1) for each button
- Clicked cell identifier (A-I)

## Workflow
1. **Identify the Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: For g3, note the cell's value before the click.
3. **Apply Rule**:
   - **g1/g2**: Use [reuse skill: flip-cell-value | when: g1/g2 click | provides: cell toggle] to toggle the cell's value.
   - **g3**:
     - If value is **0**: Use [reuse skill: flip-cell-value | when: g3 0 click | provides: cell toggle] and toggle its left neighbor (if exists).
     - If value is **1**: Use [reuse skill: flip-cell-value | when: g3 1 click | provides: cell toggle].
4. **Simultaneous Updates**: All changes are applied using the original board state before the click.

## Verification
- Confirm g1/g2 cells toggle value on click.
- Verify g3 cells toggle self and left neighbor (if exists) based on pre-click value.
- Ensure no other cells are modified during transitions.

## Constraints / Guardrails
- Only affects the clicked cell and its left neighbor for g3 0-clicks.
- Assumes left neighbor exists for g3 0-clicks; otherwise, skips neighbor toggle.
- Does not handle other neighbor interactions or glyph-specific rules beyond g1/g2 flipping.

## Output
Updated board state with cell values changed according to glyph-specific transition rules.
