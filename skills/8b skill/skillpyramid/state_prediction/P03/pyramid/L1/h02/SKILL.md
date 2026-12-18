---
name: state-prediction-p03-h02
description: |
  Skill for Glyph Transitions (P03) using toggle-cell
---

# Skill for Glyph Transitions (P03)

## Purpose
Applies glyph-specific toggle rules using the atomic `toggle-cell` operation to flip cell values.

## When to Use
[reuse skill: toggle-cell | when: glyph cell clicked | provides: value flip]  
When a cell with glyph `g1`, `g2`, or `g3` is clicked, apply the corresponding toggle rule using the atomic `toggle-cell` operation.

## Inputs / Expected Context
- The clicked cell's glyph (`g1`, `g2`, or `g3`)
- The clicked cell's current value (0 or 1)
- The cell's position on the board

## Workflow
1. **Identify Glyph**: Determine the glyph of the clicked cell (e.g., `g1`, `g2`, or `g3`).  
2. **Trigger Toggle**: [reuse skill: toggle-cell | when: glyph cell clicked | provides: value flip]  
3. **Ignore Neighbors**: No changes to neighboring cells are applied.  
4. **Boundary Handling**: Clip at board edges; no additional rules for out-of-bounds neighbors.  

## Verification
Confirm the clicked cell's value has been inverted using the original board state. No neighbor changes are expected.

## Constraints / Guardrails
- Only affects the clicked cell.
- No neighbor interactions are applied.
- Applies simultaneously with other cell updates using the original board state.

## Output
The clicked cell's value is flipped (0 ↔ 1) based on its glyph-specific rule.
