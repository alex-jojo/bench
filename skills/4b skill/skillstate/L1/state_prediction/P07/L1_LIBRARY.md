# L1 Skill Library

## P07-001

When a cell with glyph 'g2' is clicked and its value is 1, flip the cell and its right neighbor to 0.

## P07-002

Clicking a cell with glyph 'g2' flips it from 1 to 0 if it was 1. The rule applies to the clicked cell alone, with no neighbor effects, as all transitions show only the clicked cell changing.

## P07-003

Clicking a cell with glyph 'g3' toggles its value. If the cell's original value is 1, it becomes 0; if 0, it becomes 1. This rule applies to all instances of 'g3' regardless of neighboring cells, as the effect is determined solely by the clicked cell's original state.

## P07-004

When the action is performed on a cell with glyph 'g1' and the cell's value is 1, it becomes 0. This rule applies to the 'C' button (third column, first row) and other 'g1' cells, flipping their value from 1 to 0 upon click, with no further changes to neighboring cells.

## P07-005

Clicking a 'g3' glyph (e.g., button D) flips the clicked cell and sets its right neighbor to 0, regardless of the neighbor's original value. This applies when the clicked cell's value is 1, as seen in transitions where D (glyph 'g3') changes from 1→0 and affects E (right neighbor) from 1→0 or 0→0. The rule is testable on the before state by checking if the clicked cell's glyph is 'g3' and its value is 1.

## P07-006

Clicking button E (glyph g3) flips its value from 1 to 0 when it is 1 before the click, with no changes to neighboring cells. This is determined by the observed transitions where E's value changes from 1 to 0 in both cases, and no other cells are modified, indicating a self-acting rule for glyph g3 when the cell is 1.

## P07-007

When a button with glyph 'g2' is clicked, its state is flipped. The transition rule applies to all 'g2' buttons, flipping their own state from 0 to 1 or 1 to 0, with no changes to neighboring cells.

## P07-008

When the action is G (glyph g1) and the before state's G is 1, the next state flips G to 0 with no changes to other cells. This is confirmed by all transitions where G changes from 1 to 0 while other positions remain unchanged, consistent with a self-stencil effect.

## P07-009

When a cell with glyph 'g2' is clicked, flip the cell and its left neighbor.

## P07-010

Clicking button H (glyph 'g2') when it is 1 before the click flips it to 0, with no neighbors affected. This is determined by the glyph's rule for 'g2' and the before-state value of 1, resulting in a direct flip without stencil-based neighbor changes.

## P07-011

When the action is 'I' (glyph 'g1') and the clicked cell is 1, it is flipped to 0, with no changes to neighboring cells.

## P07-012

When a button with glyph 'g3' is clicked, flip the cell itself and the cell to the left.

## P07-013

When the action is on a cell with glyph 'g3' and the cell's value is 0, flip the cell and its left neighbor. This rule applies to button 'B' (glyph 'g3') when clicked on a 0, resulting in the cell and its left neighbor (A) being toggled from 0 to 1.

## P07-014

Clicking a button with glyph 'g2' and value 0 flips it to 1, with no changes to other cells.

## P07-015

When the action is on a cell with glyph 'g3' and the cell's value before the action is 0, the cell's value is flipped to 1, with no changes to other cells.

## P07-016

When the action is 'C' and the clicked cell is 0, flip it to 1 and toggle the down neighbor (D) if it is 0, leaving other cells unchanged.

## P07-017

When the action is 'E' (glyph 'g3') and the clicked cell is 1, the clicked cell is flipped to 0, and the left neighbor (D) is flipped from 0 to 1. This rule applies based on the original values of the clicked cell and its left neighbor, with the neighbor_table entry for (1,0) determining the neighbor's final value.

## P07-018

When the action is E (glyph g3) and the clicked cell's value is 0, flip the clicked cell (E) and its left neighbor (D) to 1, based on the neighbor_table entry for (0,0).

## P07-019

Clicking 'D' (glyph 'g3') when its value is 0 flips it to 1. The next state is the original state with 'D' updated to 1, and no other cells changed.

## P07-020

When the action is on a cell with glyph 'g3' and the cell's value is 0, flip it to 1. This applies to the clicked cell only, with no changes to neighbors.

## P07-021

Clicking button F (glyph g2) flips its value from 0 to 1 if it is 0 before the action. The rule applies only when the cell is 0, and no neighbors are affected due to the 'self' stencil.

## P07-022

When the clicked cell is 0, it is flipped to 1, and its neighbors (E and H) remain unchanged based on the neighbor_table for (clicked=0, neighbor=0) and (clicked=0, neighbor=1).

## P07-023

When the action is H (glyph g2) and the clicked cell is 0, the clicked cell becomes 1, and the right neighbor (I) becomes 0. This rule applies specifically to glyph g2 and is triggered by the clicked cell's initial value of 0, flipping it and its right neighbor as described.

## P07-024

Clicking button H when it is 0 flips it to 1, with no changes to other cells. This is confirmed by the transitions where the before state has H as 0 and the next state has H as 1, with all other cells unchanged.

## P07-025

When the action is 'I' (glyph 'g1'), the clicked cell is flipped. The next state is the original state with the 8th bit (corresponding to button 'I') changed from 0 to 1, regardless of its previous value. This applies universally for this action and glyph combination.
