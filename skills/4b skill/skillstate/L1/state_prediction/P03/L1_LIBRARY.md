# L1 Skill Library

## P03-001

Clicking button A (glyph g2) flips its value from 1 to 0 if it was 1 before the action. The rule applies only when the cell's original value is 1, and no neighbors are affected due to the self stencil. This is confirmed by transitions where all before states starting with '1' result in next states starting with '0'.

## P03-002

When a button with glyph 'g1' is clicked and its value is 1, the clicked cell is flipped from 1 to 0, and its right and down neighbors are also flipped from 1 to 0. This rule applies based on the glyph's identity and the clicked cell's initial state, affecting only the clicked cell and its adjacent right and down neighbors simultaneously using the original board state.

## P03-003

Clicking a g1 glyph button with value 1 flips it to 0, and its neighbors (left, right, down) are updated to 0, 0, and 1 respectively based on their original values.

## P03-004

When a button with glyph 'g2' is clicked and the clicked cell is 1, flip the clicked cell and its left neighbor (B) to 0. This rule applies to all 'g2' buttons, as observed in transitions where clicking 'C' (glyph g2) consistently flips cell C and its left neighbor B from 1 to 0, regardless of other board states.

## P03-005

When clicking a button with glyph 'g1', flip the clicked cell's value. For each neighbor in the stencil (left, down, right), update their value based on the neighbor_table: if the clicked cell is 1 and the neighbor is 1, the neighbor becomes 0; if the clicked cell is 1 and the neighbor is 0, the neighbor becomes 1. Other cases are not specified.

## P03-006

When the action is on a g1 glyph and the clicked cell's value is 1, flip the cell and its right and down neighbors.

## P03-007

Clicking a cell with glyph g2 when it is 1 flips the cell and its up and left neighbors to 0.

## P03-008

When clicking a cell with glyph 'g2' and its value is 1, flip the cell and update its neighbors as follows: if the neighbor was 0, set it to 1; if the neighbor was 1, set it to 0. This applies to the clicked cell and its up and left neighbors, as observed in the effect where F (g2) toggles itself and affects C and E.

## P03-009

When the action is clicking a cell with glyph 'g3' and the cell's value is 1, the cell's value becomes 0.

## P03-010

Clicking button E (glyph g3) toggles its own value. The next state mirrors the before state except for the 5th position (E), which is flipped regardless of its original value. This applies when the action is E and the glyph is g3, with no neighbor effects.

## P03-011

Clicking a 'g3' glyph cell with value 1 flips it to 0, leaving all other cells unchanged. This rule applies when the action targets a 'g3' glyph and the cell's value is 1, as evidenced by transitions where G (glyph 'g3') changes from 1 to 0 while other cells remain stable.

## P03-012

When the action is on a 'g1' glyph cell with a value of 1, the left neighbor and the cell itself are set to 0, regardless of other board states.

## P03-013

Clicking 'H' (glyph 'g1') flips the cell and its right neighbor (I) if the cell was 1 before the click. The cell itself is always flipped, and the right neighbor is toggled only when the original cell value is 1.

## P03-014

Clicking a cell with glyph 'g1' flips its value from 1 to 0, as observed in transitions where the 8th index (button 'I') changes from 1 to 0 regardless of prior state, consistent with the glyph's rule.

## P03-015

Clicking button A (glyph g2) flips its value from 0 to 1 if it is 0, with no effect on other cells. This is confirmed by transitions where the first cell changes from 0 to 1 in all cases where the before state has the first cell as 0, and no other cells are modified.

## P03-016

When the action is 'C' (glyph 'g2') and the clicked cell's value is 1, flip the clicked cell and its left neighbor (B). This rule is derived from the observed transitions where clicking 'C' (value 1) flips C to 0 and B from 0 to 1, consistent across both provided examples.

## P03-017

When clicking a button with glyph 'g1', if the clicked cell's value is 0, it flips to 1. No neighboring cells are affected. This rule applies to all 'g1' buttons, as evidenced by transitions where the clicked cell (B) changes from 0 to 1 in all cases where the before state had 0 in that position, with no changes to other cells.

## P03-018

When the action is F (glyph g2) and the clicked cell is 1, the cell flips to 0, and neighbors C and E are updated based on the neighbor_table [0,1,1,0], where (clicked, neighbor) pairs determine the final value.

## P03-019

When the action is 'F' (glyph 'g2') and the clicked cell is 1, flip it to 0 and set its up and left neighbors to 1 if they were 0.

## P03-020

Clicking 'C' (glyph g2) flips the cell from 0 to 1 if its value is 0, as evidenced by all transitions where the third position (C) changes from 0 to 1 regardless of surrounding states, confirming a direct flip rule for g2 on 0.

## P03-021

When the action is 'D' (glyph 'g3'), the third column (index 3) is flipped from 0 to 1 regardless of the clicked cell's value, as evidenced by all transitions flipping the third column in the state_diff.

## P03-022

When the action is on a cell with glyph 'g3' and the cell's value is 0, it flips to 1. This rule applies independently of neighboring cells, as the stencil for 'g3' only affects the clicked cell itself.

## P03-023

Clicking button F (glyph g2) flips its value from 0 to 1 when the current state is 0, as evidenced by transitions where the 5th index (F) changes from 0 to 1 in all observed before states. The rule applies specifically to glyph g2 and the cell's value being 0, with no other properties varying across the transitions.

## P03-024

Clicking button G (glyph g3) toggles its own value. When the action is G, the clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells. This rule applies specifically to glyph g3 and is determined by the clicked cell's original state.

## P03-025

Clicking button H (glyph g1) flips its value from 0 to 1 if it is 0 in the before state, with no changes to other cells.

## P03-026

When the action is 'I' (glyph g1) and the clicked cell is 0, the next state flips the clicked cell to 1, leaving all other cells unchanged.
