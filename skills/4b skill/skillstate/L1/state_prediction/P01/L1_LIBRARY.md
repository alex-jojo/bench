# L1 Skill Library

## P01-001

When clicking a cell with glyph 'g3' that is in state 1, the clicked cell and its left neighbor are flipped to 0, while other neighbors remain unchanged. This rule applies specifically to glyph 'g3' cells in state 1, triggering a state transition where the clicked cell and left neighbor are set to 0 based on the neighbor_table for (clicked=1, neighbor=1) and (clicked=1, neighbor=0).

## P01-002

Clicking a cell with glyph 'g1' and value 1 changes it to 0, with no changes to neighboring cells.

## P01-003

When the action is 'C' (glyph g3), the second and third cells in the first row (positions 1 and 2) are flipped to their opposite values. This rule is derived from transitions where clicking 'C' consistently toggles these specific cells regardless of their initial state, as observed in all provided examples.

## P01-004

When the action is 'D' (glyph 'g3') and the clicked cell's value is 1, it flips to 0. The stencil is 'self', affecting only the clicked cell, with no changes to neighbors. This rule applies when the clicked cell is 1, resulting in a state change where the cell's value becomes 0.

## P01-005

When the action is 'E' (glyph 'g2') and the clicked cell is 1, flip the cell and its left and right neighbors. This rule applies to all instances where the clicked cell is g2 and its value is 1, resulting in the cell and adjacent left/right cells being toggled from 1 to 0.

## P01-006

When the clicked cell has glyph 'g2', flip the clicked cell and its right neighbor.

## P01-007

When the action is 'F' (glyph g2) and the clicked cell (F) is 1 before the click, the cell flips to 0. The next state is identical to the before state except for the fifth position (F), which changes from 1 to 0. This rule applies specifically to glyph g2 and the value of the clicked cell before the action.

## P01-008

Clicking a button with glyph 'g2' when it is 1 sets the button and its right neighbor to 0.

## P01-009

When clicking a cell with glyph g2 and the cell's value is 1, flip the cell and its right neighbor.

## P01-010

When the action is H (glyph g1), if the clicked cell's value is 1, it becomes 0. Otherwise, it remains unchanged.

## P01-011

Clicking button I (glyph g1) flips its value from 1 to 0 when the cell is 1, as evidenced by the consistent transition of the 8th position (button I) from 1 to 0 across all provided states.

## P01-012

When the action is on button B (glyph g3) and the clicked cell is 1, flip the left neighbor (A) and the clicked cell (B) to 0 and 1 respectively, based on their original values.

## P01-013

Clicking a 'g1' button with value 0 flips it to 1, with no changes to neighbors.

## P01-014

When clicking a button with glyph 'g3' and the clicked cell's value is 1, flip the clicked cell and its left neighbor.

## P01-015

Clicking a button with glyph 'g3' flips its value from 0 to 1 if it was 0 before the click. The action affects only the clicked cell, changing its state independently of neighboring tiles.

## P01-016

When the action is on button C (glyph g3) and the cell's value is 0, it flips to 1. No neighbors are affected.

## P01-017

When the action is 'D' (glyph 'g3'), flip the value of the clicked cell (D). This rule applies regardless of the cell's prior state, as all observed transitions show D's value toggling between 0 and 1 upon interaction.

## P01-018

Clicking 'E' (glyph g2) flips it from 0 to 1 if it was 0, with no changes to neighbors. This is confirmed by transitions where the fifth character (E) consistently changes from 0 to 1 in all before states, while other cells remain unchanged, indicating a direct flip rule for g2 when the cell is 0.

## P01-019

Clicking button F toggles its value from 0 to 1 if it is 0 in the before state, with no changes to other cells.

## P01-020

When the action is 'G' and the clicked cell's value is 0, it flips to 1. The rule applies only to the clicked cell (G), with no changes to neighboring cells, based on the cell's original state before the action.

## P01-021

Clicking button H (glyph g1) flips its value from 0 to 1 when it is 0, with no effect on neighboring cells. This is determined by the observed transitions where H's state changes exclusively when it is 0, and the effect is confined to the cell itself.

## P01-022

Clicking button 'I' flips it from 0 to 1 when it is 0, with no effect on neighboring cells.
