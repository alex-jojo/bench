---
name: p04-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Glyph g1
- **Rule**: Toggle the clicked cell regardless of its value. If the cell is 0, flip to 1; if 1, flip to 0. No neighbors are affected. Boundary handling: no neighbors exist for edge cells, so no changes beyond the clicked cell.

## Glyph g2
- **Rule**: If the clicked cell is 1, toggle itself and its right neighbor (if exists). If the clicked cell is 0, toggle only itself. Boundary handling: right neighbor exists only if column < 3.

## Glyph g3
- **Rule**: If the clicked cell is 0, toggle itself and its left neighbor (if exists). If the clicked cell is 1, toggle only itself. Boundary handling: left neighbor exists only if column > 1.

## General behavior
- All changes are applied simultaneously using the original board state. Unaffected cells remain unchanged. No chained clicks or intermediate rewards.
