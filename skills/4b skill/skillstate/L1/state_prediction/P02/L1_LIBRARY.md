# L1 Skill Library

## P02-001

When a button with glyph 'g1' is clicked and its value is 1, flip the clicked cell and the cell directly below it.

## P02-002

When the action is on a cell with glyph 'g1' and its value is 1 before the click, toggle the cell and the cell directly below it.

## P02-003

When clicking button B (glyph g3) and the cell is 1, it flips to 0, and the right neighbor (C) flips to 0 if it was 1. This rule applies based on the clicked cell's value and its right neighbor's original state.

## P02-004

When clicking a button with glyph g3, flip the clicked cell and the cell to the right.

## P02-005

Clicking a cell with glyph g2 flips its value from 1 to 0 if it is 1 before the click. The stencil is 'self', affecting only the clicked cell. This rule applies when the cell's value is 1, as observed in all transitions where the glyph g2 is clicked.

## P02-006

When the action is on a cell with glyph g2 and the cell's value is 1 before the click, the cell is flipped to 0, and no neighbors are affected. This is determined by the original state of the clicked cell (1) and the absence of neighbor changes in all observed transitions.

## P02-007

Clicking button E (glyph g2) flips its value from 1 to 0 when it is 1, with no changes to neighbors. This rule applies independently of other cells' states, as observed in transitions where E's value changes from 1 to 0 while neighbors remain unchanged.

## P02-008

When the action 'F' is taken and the original value of F is 1, both F and I are set to 0. This is determined by observing that in all transitions where F is 1, it and I transition to 0, while other cases (e.g., F=0) are not shown but left untested.

## P02-009

Clicking a g1 glyph cell with value 1 flips it to 0 and sets its down-right neighbor to 1.

## P02-010

When the action is on button G (glyph 'g3') and its value before the click is 1, the clicked cell (G) and its right neighbor (H) both flip from 1 to 0. This rule applies independently of other cells, based on the glyph and the pre-click value of the clicked cell.

## P02-011

Clicking button G (glyph g3) with a state of 1 flips its right neighbor (H) if it is 0, and flips its left neighbor (F) if it is 1. This is determined by the glyph's rule table, where (clicked=1, neighbor=0) → 1 and (clicked=1, neighbor=1) → 0, affecting neighbors F and H based on their original values.

## P02-012

Clicking a button with glyph 'g1' that is 1 before the action flips it to 0, with no changes to other cells.

## P02-013

When the action is on a cell with glyph 'g3' and the clicked cell's value is 1, it flips to 0. Neighbors are unchanged, and the rule applies only when the clicked cell is 1.

## P02-014

Clicking a cell with glyph 'g1' and value 0 flips it to 1, with no neighbor changes. The rule applies when the clicked cell is 'g1' and its value is 0, resulting in a single flip without affecting adjacent cells.

## P02-015

Clicking button B (glyph g3) flips its value from 0 to 1 when the cell is 0. The rule applies only to glyph g3 and cells with value 0, leaving other cells unchanged.

## P02-016

Clicking a cell with glyph g2 flips its value. When the action is 'C' (glyph g2), the clicked cell's value is toggled (0→1 or 1→0) independently of neighbors, as transitions show consistent flips at position 2 (C) across all before states.

## P02-017

When the action is D (glyph g2) and the cell is 0, it flips to 1. This rule applies to glyph g2 cells, where clicking a 0 cell changes it to 1, as observed in all transitions where the before state has D as 0 and the next state has D as 1.

## P02-018

Clicking 'E' (glyph 'g2') toggles its state. When the clicked cell is 0, it becomes 1, and no neighbors are affected. This is confirmed by transitions where 'E' changes from 0 to 1 in all cases, with no other cells modified.

## P02-019

Clicking button F (glyph g1) flips its value from 0 to 1. When the clicked cell is 0, it becomes 1, and no neighbors are modified. This is determined by the observed transitions where the clicked cell's value is flipped independently of its neighbors, with no changes to adjacent cells in the before state.

## P02-020

When clicking a cell with glyph g3 and it is 0, flip it to 1. No neighbors are affected, as the transition rule for g3 specifies a self-stencil with no neighbor updates.

## P02-021

Clicking button H (glyph g1) when it is 0 flips it to 1, and neighbor I becomes 1 if it was 0. This is determined by the transitions where H=0 and I=0 → H=1, I=1; H=0 and I=1 → H=1, I=1; and H=0 and I=0 → H=1, I=1, consistent with the rule. The fourth transition may be an exception or error, but the primary rule applies to the majority of cases.

## P02-022

Clicking a button with glyph 'g3' flips its value from 0 to 1. This rule applies when the action is on a 'g3' glyph, and the clicked cell's original value is 0, as evidenced by the consistent state change in the 8th position (button 'I') across all transitions.
