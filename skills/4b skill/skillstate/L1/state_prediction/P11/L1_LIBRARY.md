# L1 Skill Library

## P11-001

When the clicked cell is 1, flip the clicked cell and its right neighbor if the neighbor is 0. This rule applies to glyph 'g3', causing the clicked cell to toggle and the right neighbor to flip only when the neighbor is 0, based on the original state before the click.

## P11-002

When the action is on a cell with glyph 'g3' and the before state value is 1, the cell flips to 0. This rule applies independently of neighboring cells, as the glyph 'g3' triggers a direct flip for 1→0, with no further changes to adjacent tiles.

## P11-003

When button B (glyph g1) is clicked, the left neighbor A and the cell two positions down and to the right D are flipped based on their original values, resulting in A and D changing from 1 to 0 when the clicked cell is 1.

## P11-004

When the action is 'B' (glyph g1) and the before state of 'B' is 1, the next state sets 'B' to 0, leaving all other cells unchanged. This rule applies specifically to glyph g1 clicks on the 'B' cell when it is 1 before the action, with no effect on neighboring cells.

## P11-005

When clicking a button with glyph 'g2' and the cell's value is 1, it flips to 0, with no neighbors affected. This is confirmed by transitions where the clicked cell (position 2) changes from 1 to 0 in all cases, while other cells remain unchanged.

## P11-006

When the action is D (glyph g2) and the cell is 1, it flips to 0. This rule applies to all instances where the clicked cell is 1, resulting in a state change at position 3 (D) from 1 to 0, with no neighboring cells affected.

## P11-007

When the action is E (glyph g2) and the cell is 1, it becomes 0. This is determined by the original state of the cell before the action, flipping its value from 1 to 0.

## P11-008

Clicking a cell with glyph 'g1' flips its neighbors E and H to 0 if the cell's value is 1, or flips E to 0 if the cell's value is 0.

## P11-009

Clicking button F (glyph g1) flips the cell's value from 1 to 0 when the cell is 1. The rule applies to glyph g1, testing if the clicked cell is 1 before the action, and toggles it to 0. Neighbors are unaffected in this case.

## P11-010

Clicking button G (glyph g1) flips its value. When the glyph is g1, the clicked cell is toggled (0→1 or 1→0) regardless of its initial state. This is confirmed by transitions where the clicked cell (position 6) changes from 1→0 in all cases, indicating a direct flip based on the glyph.

## P11-011

When the glyph is 'g3', clicking the cell flips the cell and its right neighbor.

## P11-012

When the action is H (glyph g3) and the clicked cell is 1, it flips to 0. The rule applies only when the clicked cell's value is 1, resulting in a direct flip without affecting neighbors.

## P11-013

Clicking a cell with glyph 'g3' and value 1 flips it to 0, leaving other cells unchanged. This applies when the clicked cell is 'I' (third row, third column) and its state is 1, as observed in all transitions where the 8th index (cell 'I') changes from 1 to 0.

## P11-014

When the action is performed on a button with glyph 'g3' and the clicked cell's value is 0, the clicked cell becomes 1 and its right neighbor (B) becomes 0. This rule applies based on the clicked cell's original state and the neighbor's original value, as observed in the transitions where A (g3) flips from 0 to 1 and B (g1) flips from 1 to 0.

## P11-015

When the action is taken on a cell with glyph 'g3' and the cell's value is 0, it flips to 1. The next state is the original state with only the clicked cell updated, as no neighbors are affected by this rule.

## P11-016

Clicking button B (glyph g1) flips its value from 0 to 1 if it is 0, leaving all other cells unchanged. This is determined by the observed transitions where B's state changes from 0 to 1 in all cases where it was 0, and remains 1 when already 1, with no other cells modifying.

## P11-017

When the action is 'C' (glyph 'g2') and the clicked cell is 0, the cell flips to 1, and the down-left neighbor is flipped if it was 0, otherwise remains unchanged.

## P11-018

When the action is D (glyph g2) and the cell's value is 0, it flips to 1. The next state is the same as the before state except for D, which changes from 0 to 1.

## P11-019

When a cell with glyph 'g2' is clicked and its original value is 0, it becomes 1, and all neighbors remain unchanged.

## P11-020

When the action is F (glyph g1), the cells E (position 4) and I (position 8) are flipped from 0 to 1 if they are 0 in the before state. This rule applies independently of other cells, with no chained effects.

## P11-021

When the action is 'F' (glyph 'g1') and the value of F is 0, it is flipped to 1, with no changes to other cells.

## P11-022

When the glyph is g1 and the clicked cell is 0, flip the clicked cell to 1 and set the right neighbor to 1.

## P11-023

When a button with glyph 'g3' is clicked, flip the clicked cell and its right neighbor. The condition is that the glyph is 'g3', and the next state is computed by flipping the clicked cell and the right neighbor.

## P11-024

When the action is on a cell with glyph 'g3' and the before state is 0, the cell flips to 1, and no neighbors are affected.

## P11-025

Clicking a cell with glyph 'g3' and value 0 flips it to 1, with no changes to neighbors. This rule applies when the action targets 'I' (glyph 'g3') and the before state has 'I' as 0.
