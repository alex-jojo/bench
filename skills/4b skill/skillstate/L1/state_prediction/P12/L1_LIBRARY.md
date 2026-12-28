# L1 Skill Library

## P12-001

When the action is 'D' (glyph 'g2') and the clicked cell's value is 1, the clicked cell and its up neighbor are flipped. The rule applies only when the clicked cell is 1, as the effect varies based on the initial state.

## P12-002

Clicking 'A' (glyph g2) flips it from 1 to 0 if it was 1 before the action, with no changes to neighbors. This is confirmed by transitions where the first character (A) changes from 1→0 while other cells remain unchanged, consistent with a self-stencil effect.

## P12-003

When the action is 'E' (glyph 'g2') and the clicked cell is 1, the self cell and its up and left neighbors are flipped to 0. This rule applies based on the original state values before the click, affecting cells B, D, and E in the 3x3 grid.

## P12-004

Clicking a 'g1' cell flips its value (0→1 or 1→0), and its right and lower neighbors are flipped from 0 to 1 regardless of their original state. This rule applies when the cell's glyph is 'g1', and the action is 'B' (or any 'g1' cell).

## P12-005

When a button with glyph 'g1' is clicked, the clicked cell is flipped (0→1 or 1→0), and its right neighbor is flipped based on the original values: if the clicked cell was 1 and the neighbor was 0, the neighbor becomes 1; if the clicked cell was 1 and the neighbor was 1, the neighbor becomes 0.

## P12-006

Clicking a 'g1' glyph toggles the cell's value and sets its down neighbor based on the neighbor_table entry for (clicked, neighbor).

## P12-007

When the action is 'C' (glyph 'g3') and the clicked cell is 1, it flips to 0. No neighbors are affected, as the stencil is 'self' and the clicked cell's value is 1 before the action.

## P12-008

When the action is E (glyph g2) and the clicked cell's value is 1, flip the left neighbor (D) and the self (E) to 0.

## P12-009

When the action is E (glyph g2) and the cell's value is 1, it becomes 0. The rule applies to cells with glyph g2, flipping their value regardless of neighbors, as evidenced by the consistent transformation of E from 1 to 0 in both observed states.

## P12-010

Clicking a button with glyph 'g1' flips the clicked cell and the cell directly below it. The condition is that the button's glyph is 'g1', and the next state is computed by flipping the clicked cell and its downward neighbor based on their original values.

## P12-011

When the action is F (glyph g1) and the clicked cell's value is 1, it flips to 0, with no changes to neighboring cells.

## P12-012

When the action is clicking a cell with glyph 'g3', flip its own value.

## P12-013

When the action is 'H' (glyph 'g3'), the cell 'H' flips its value from 1 to 0 or 0 to 1, regardless of its prior state. This rule applies specifically to the 'g3' glyph, as observed in transitions where the only change is the flip of the clicked cell's value.

## P12-014

When the action is taken on a cell with glyph 'g1' and the cell's value is 1, it flips to 0. This rule is confirmed by transitions where button I (glyph 'g1') changes from 1 to 0 in all cases, with no neighbor modifications.

## P12-015

Clicking 'D' (glyph g2) flips the cell itself and the cell above (A) if the clicked cell is 0. The rule applies when the clicked cell is 0, resulting in the clicked cell becoming 1 and the cell above (A) flipping to 1.

## P12-016

Clicking a button with glyph 'g2' flips its value. When action 'A' is performed, the clicked cell (A) is flipped from 0 to 1 if it was 0, or 1 to 0 if it was 1. This rule applies independently of neighboring cells, as all transitions show only the clicked cell changing.

## P12-017

When the action is on button B (glyph g1) and the clicked cell is 0, the clicked cell is flipped to 1, and its right and down neighbors are set to 0 if they were 1.

## P12-018

When a cell with glyph 'g1' is clicked, its value flips (0→1 or 1→0), and the right neighbor's value is updated according to the neighbor_table: if the clicked cell was 0 and the neighbor was 1, the neighbor becomes 0; if the clicked cell was 1 and the neighbor was 0, the neighbor becomes 1. This rule applies independently of the board state, as demonstrated by consistent transitions across all observed examples.

## P12-019

When the action is 'B' (glyph 'g1') and the clicked cell is 0, the clicked cell is flipped, and the down neighbor (E) is flipped based on the original values.

## P12-020

When a g2 button is clicked and its value is 0, the clicked cell, its up neighbor, and its left neighbor are flipped to 1.

## P12-021

When the action is on a g2 glyph and the clicked cell is 0, the clicked cell and the cell above it are flipped. This rule is derived from the observed effect where clicking E (g2, 0) caused E and B (above) to change from 0 to 1, aligning with the state_diff and next_state transitions.

## P12-022

Clicking button B (glyph g1) when it is 0 flips it to 1, with no changes to neighboring cells. This rule applies specifically to the action 'B' when the before state of B is 0, resulting in a state where B becomes 1 and all other cells remain unchanged.

## P12-023

When the glyph is 'g3', clicking the cell flips its value from 0 to 1. This rule applies to the action 'C' as observed in transitions where the clicked cell is 0 before the action, and the next state reflects a flip to 1. The rule is testable by checking the glyph and the cell's original value (0) before the action, with no neighbor changes.

## P12-024

When clicking a cell with glyph 'g2' and its value is 0, the cell is flipped to 1, and no neighboring cells are modified.

## P12-025

Clicking 'E' flips it from 0 to 1 if it is 0 before the action, with no changes to other cells.

## P12-026

When the action is F (glyph g1) and the clicked cell is 0, the clicked cell flips to 1, and the down neighbor (I) flips from 1 to 0. This rule applies because the clicked cell's value is 0, triggering a flip, and the down neighbor's value (1) is modified based on the glyph's neighbor_table entry for (0,1).

## P12-027

When the action is on a cell with glyph 'g1' and the cell is 0, it becomes 1. No other cells are changed.

## P12-028

When the action 'G' (glyph 'g3') is applied to a cell with value 0, it flips to 1. The cell's neighbors remain unchanged. This rule applies to all instances where the clicked cell's original value is 0, and the glyph is 'g3'.

## P12-029

When the action is H and the current value of H is 0, it is flipped to 1. This is determined by the clicked cell's original value, as there are no neighbors to affect.

## P12-030

Clicking button 'I' (glyph 'g1') flips a 0 to 1 without affecting neighbors. The rule applies when the clicked cell is 0, resulting in a state change only at the clicked position.
