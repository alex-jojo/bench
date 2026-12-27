# L1 Skill Library

## P08-001

Clicking button A (glyph g3) sets A and B to 0 if they are 1. The rule applies when A is 1, flipping A and B to 0, while other cells remain unchanged. This is consistent across transitions where A and B are 1 before the action, resulting in their values being 0 after.

## P08-002

Clicking button A (glyph g3) with value 1 changes it to 0, and sets the cell to the right (B) and below (D) to 0. If the cell is 1, the clicked cell becomes 0, and its right and down neighbors are set to 0. If the cell is 0, no changes occur.

## P08-003

When a cell with glyph 'g1' is clicked and its value is 1, the cell becomes 0 and the cell directly below is flipped from 0 to 1.

## P08-004

When the action is on a cell with glyph 'g1' and the cell's value before the click is 1, the cell is flipped to 0, with no changes to neighboring cells.

## P08-005

Clicking button C (glyph g2) flips it from 1 to 0 if it was 1 before, with no changes to other cells. This rule applies when the clicked cell's value is 1 and its glyph is g2, as evidenced by all transitions where the third character (C) changes from 1 to 0 while other positions remain unchanged.

## P08-006

When the action 'D' (glyph 'g2') is clicked, if the cell's value is 1, it flips to 0. This rule applies to all instances where the cell is 1, as observed in the transitions. The effect is a direct flip of the clicked cell's value, regardless of neighboring cells, based on its original state.

## P08-007

When the action is 'E' (glyph 'g1') and the clicked cell's value is 1, the cell flips from 1 to 0, and the neighbor directly below (H) flips from 0 to 1. This rule applies only when the clicked cell is 1, with the neighbor's original value being 0, as determined by the neighbor_table for (clicked=1, neighbor=0).

## P08-008

When the action is E (glyph g1) and the clicked cell is 1, it becomes 0. No neighbors are affected.

## P08-009

Clicking button F (glyph g3) flips it from 1 to 0 if it was 1, with no changes to neighboring cells. The rule applies when the clicked cell's value is 1, and neighbors remain unchanged regardless of their original state.

## P08-010

When the action is 'G' (glyph 'g2') and the clicked cell is 1, the clicked cell is flipped to 0, and the right neighbor (H) is flipped to 0 if it was 1. This rule applies based on the original values of the clicked cell and its right neighbor before the action.

## P08-011

When the action is H and the value of H is 1, the button H and its right neighbor I are both set to 0 in the next state.

## P08-012

Clicking button H (glyph g3) flips its value from 1 to 0 if the before-state value is 1, with no changes to neighboring cells. This is confirmed by transitions where H’s value consistently changes from 1 to 0 across different board states, while other cells remain unchanged.

## P08-013

Clicking a cell with glyph 'g1' flips its value. When the action is 'I' (button I), the glyph is 'g1', so the cell's value is flipped from 1 to 0, with no changes to neighbors.

## P08-014

When clicking a button with glyph 'g3' and the clicked cell's value is 0, flip the clicked cell and its right neighbor (B).

## P08-015

When the action is performed on a cell with glyph 'g3' and the cell's value is 0, it flips to 1. The next state is the original state with the first bit (index 0) changed from 0 to 1, leaving all other cells unchanged.

## P08-016

When the action is 'B' (glyph 'g1') and the clicked cell's value is 0, the clicked cell (B) and its down neighbor (E) are flipped to 1. This rule applies based on the glyph and the pre-click value, with no other changes to the board.

## P08-017

Clicking button B (glyph g1) flips its value from 0 to 1 when the cell is 0, with no other changes to the board. This is confirmed by the transitions where B's value changes from 0→1 in all cases, while other cells remain unchanged, consistent with the rule that only the clicked cell is flipped.

## P08-018

When the action is applied to a cell with value 0, it flips to 1. The effect is a direct toggle of the clicked cell's state, with no changes to neighboring cells.

## P08-019

When the action is D (glyph g2) and the clicked cell is 0, flip it to 1. The next state is the same as the before state except for the clicked cell, which is toggled.

## P08-020

When the action is E (glyph g1) and the clicked cell is 0, flip the clicked cell and its down neighbor (H).

## P08-021

When the action is on a cell with glyph 'g1' and the cell's value before the action is 0, flip it to 1. Otherwise, no change.

## P08-022

When the action is on a cell with glyph 'g3', flip the cell's value from 0 to 1. This rule applies regardless of the cell's original state, as evidenced by transitions where the 5th character (F) consistently changes from 0 to 1 upon clicking 'g3'.

## P08-023

Clicking button G (glyph 'g2') flips its value from 0 to 1 if the cell is 0. This rule is derived from transitions where the before state's position 6 (G) is 0 and the next state is 1, indicating a direct flip when the cell is 0. The rule applies only to the specific cell G and its value, with no effect on neighbors as per the observed state changes.

## P08-024

When the action is a button with glyph 'g3' and the clicked cell is 0, the next state flips the clicked cell to 1 and sets its right neighbor (I) to 0, based on the original board values before the click.

## P08-025

When the action is on a button with glyph 'g3' and its current value is 0, the next state flips it to 1. This rule applies specifically to button H, where clicking it changes its state from 0 to 1 without affecting other cells, as confirmed by the consistent transitions in the observed effect.

## P08-026

Clicking button 'I' (glyph 'g1') flips its value. If the clicked cell is 0, it becomes 1; if 1, it becomes 0. This rule applies regardless of neighboring cells, as transitions show only the clicked cell changes in all cases.
