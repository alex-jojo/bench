# L1 Skill Library

## P06-001

Clicking button A (glyph 'g2') flips its value to 0 if it was 1. The transition rule for 'g2' applies when the clicked cell is 1, changing it to 0. This is confirmed by the observed state_diff where the first character (A) changes from 1 to 0 in all transitions, regardless of other cells' values.

## P06-002

When clicking a cell with glyph 'g2' and the cell's value is 1, flip the cell and its left neighbor.

## P06-003

When the action is 'C' (glyph 'g2') and the clicked cell is 0, flip the clicked cell and its left neighbor (B).

## P06-004

Clicking a 'g3' glyph button with a value of 1 flips it to 0, with no changes to neighboring cells. This rule applies to all 'g3' buttons, as their transitions depend solely on the clicked cell's original value.

## P06-005

When the action is 'D' (glyph 'g3') and the cell is 1, it flips to 0. This is confirmed by the observed transitions where clicking 'D' changes its value from 1 to 0 in all cases, consistent with a flip rule applied to the cell's original state.

## P06-006

When the action is on a g1 cell with value 1, flip the cell and neighbors based on their original values: neighbors with value 0 become 1, and neighbors with value 1 become 0.

## P06-007

Clicking a cell with glyph 'g2' and value 0 flips it to 1, and each neighbor is flipped based on the neighbor_table_00_01_10_11. If the neighbor's original value is 1, it becomes 0; if 0, it becomes 1.

## P06-008

When the action is on a cell with glyph 'g1' and the cell's value is 1, the cell becomes 0, its right and down neighbors are updated based on the neighbor_table entries for (1, 0) and (1, 1), resulting in the right neighbor becoming 1 and the down neighbor becoming 0.

## P06-009

When clicking a cell with glyph 'g1' that is 1, flip the cell to 0 and set its right_down neighbors (right and down) to 1, based on their original values.

## P06-010

When the action is H and the clicked cell's value is 0, the next state flips H to 1, flips the up (E) and left (G) neighbors based on their original values, and leaves other cells unchanged.

## P06-011

Clicking button F with glyph g3 flips it from 1 to 0 when the cell is 1, leaving other cells unchanged. This rule applies when the clicked cell is 1, as observed in transitions where F's value changes from 1 to 0 while all other cells remain the same.

## P06-012

Clicking a cell with glyph 'g1' flips the cell and its right neighbor. This rule applies when the clicked cell's glyph is 'g1', and the effect is determined by the neighbor_table entry for (clicked, neighbor) = (1,1), resulting in both the clicked cell and its right neighbor being set to 0.

## P06-013

When clicking a cell with glyph 'g1' and the cell's value is 1, the cell is flipped (0→1 or 1→0) and its right neighbor is flipped based on the original values. For (clicked=1, neighbor=0), the neighbor becomes 1; for (clicked=1, neighbor=1), the neighbor becomes 0.

## P06-014

When the action is 'I' (glyph 'g1') and the clicked cell is 1, it flips to 0 without affecting neighbors. This is confirmed by transitions where the clicked cell changes from 1 to 0 in all cases, with no changes to adjacent cells, aligning with the 'self' stencil rule for 'g1'.

## P06-015

Clicking a cell with glyph 'g2' flips its value. If the cell is 0, it becomes 1; if 1, it becomes 0. This applies when the cell's value is 0, as observed in transitions where the clicked cell (A) changes from 0 to 1 in all cases, regardless of neighboring states.

## P06-016

When a button with glyph 'g2' is clicked, the clicked cell and its left neighbor are flipped. This rule applies to all instances where the action is performed on a 'g2' glyph button, regardless of the initial state.

## P06-017

When the action is 'C' (glyph 'g2') and the clicked cell's value is 0, the next state flips the values of B and C to 1. This is determined by observing that clicking 'C' (0) consistently changes B and C in all transitions where the clicked cell is 0, regardless of other cell states.

## P06-018

When the action is B (glyph 'g3') and the cell is 0, it becomes 1. The rule applies to cells with glyph 'g3' when their value is 0, flipping them to 1 without affecting neighbors.

## P06-019

Clicking button D flips its value. The condition is that the cell is 0, resulting in a transition to 1. The rule applies independently of neighboring cells, as the effect is a direct flip of the clicked cell's state.

## P06-020

When clicking a cell with glyph 'g1' that is 0, the cell becomes 1, and its right and down neighbors (if they are 1) become 0. This rule applies based on the original state before the click, with neighbors updated independently according to their original values.

## P06-021

When the action is on a cell with glyph 'g2' and the clicked cell's value is 1, the cell flips to 0. Its up (row-1) and left (column-1) neighbors are flipped: if the neighbor was 0, it becomes 1; if the neighbor was 1, it becomes 0. This applies only when the clicked cell is 1, and neighbors are processed based on their original values before the click.

## P06-022

When clicking a 'g2' glyph button with a value of 0 before the click, the clicked cell flips to 1, and its up and left neighbors are flipped (0→1 and 1→0) based on their original values.

## P06-023

When the action is clicking a cell with glyph 'g1' and the cell's value is 0, the cell is flipped, and the right and down neighbors are flipped.

## P06-024

When the action is on a 'g2' glyph button with a value of 1, the clicked cell becomes 0, and all adjacent neighbors are flipped (0 becomes 1 and 1 becomes 0).

## P06-025

When the clicked cell has glyph 'g2' and its value is 0, the clicked cell is flipped to 1, and all its neighbors that are 0 are flipped to 1.

## P06-026

Clicking button F (glyph g3) flips its value. The action toggles the state of the clicked cell if its glyph is g3, regardless of its original value.

## P06-027

When the glyph is 'g1' and the clicked cell is 0, the clicked cell becomes 1 and the right neighbor becomes 0.

## P06-028

Clicking a 'g1' glyph cell (e.g., G) with value 0 flips the cell and its right neighbor (H) from 0 to 1. This rule applies when the glyph is 'g1' and the clicked cell is 0, as evidenced by transitions where G (0) and H (0) both become 1. The effect is determined by the glyph and the cell's pre-click value, not the goal or other clicks.

## P06-029

Clicking button 'I' flips its value from 0 to 1 when it is 0, and from 1 to 0 when it is 1, based on the observed state transitions where the 8th index (cell 'I') is the only changed position in all examples.
