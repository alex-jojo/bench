# L1 Skill Library

## P05-001

Clicking a 'g2' cell with value 1 flips it to 0. If the cell's value is 1 and its glyph is 'g2', the clicked cell toggles from 1 to 0, with no neighbor changes due to the 'self' stencil.

## P05-002

When the action is on a cell with glyph 'g1' and the cell's value is 1, the clicked cell and the cell directly below it are set to 0. This rule applies based on the glyph and the clicked cell's original value, with neighbors affected as per the stencil.

## P05-003

When the action is on a cell with glyph 'g1', the cell is flipped (0→1 or 1→0), and its lower neighbor is flipped based on the original values. The lower neighbor's final value is determined by the neighbor_table entry for (clicked_value, neighbor_value), which flips the neighbor if the clicked cell was 1.

## P05-004

Clicking button C (glyph 'g2') flips its value from 1 to 0, as evidenced by all transitions showing the third character (button C) changing from 1 to 0. The rule applies to 'g2' glyphs, aligning with shared transition rules for buttons A, C, and G, though the action 'C' specifically triggers this flip.

## P05-005

When the action is D (glyph g3) and the clicked cell is 1, the neighbor E is flipped to 0, and the clicked cell D is flipped to 0. This rule applies when the neighbor E is 1, resulting in both D and E becoming 0. Other transitions may involve different conditions, but this rule is testable on the before state.

## P05-006

When a button with glyph 'g3' is clicked, the cells at positions 3 and 4 (D and E) are flipped. This rule applies to all buttons with glyph 'g3', as evidenced by the consistent toggling of these two cells across all observed transitions.

## P05-007

When the action is taken on cell E (glyph 'g3') and the clicked cell is 1, flip E and its right neighbor F. This rule is triggered by the glyph 'g3' and the value of the clicked cell (E) being 1, resulting in both E and F being set to 0 in the next state.

## P05-008

When the action is E (glyph g3) and the clicked cell is 1, the clicked cell (E) and its right neighbor (F) are flipped. This results in E changing from 1 to 0 and F changing from 0 to 1, as observed in the transitions where the before state has E=1 and F=0.

## P05-009

When a button with glyph 'g1' is clicked, it toggles itself and the cell directly below it. This is determined by observing that clicking 'F' (g1) changes its own value and the cell below it (I), consistent across transitions where the before state has 'F' as 1 and 'I' as 1, resulting in both becoming 0.

## P05-010

Clicking 'F' (glyph 'g1') flips it to 0 and sets the cell to the right (I) to 1 if 'F' was 1 before the action. The rule applies when the clicked cell's value is 1, triggering a direct flip of 'F' and a toggle of 'I' based on its original state.

## P05-011

When the action is applied to a cell with glyph 'g2', if the cell's value is 1, it flips to 0; otherwise, it remains unchanged. This applies specifically to the 'G' cell (row 3, column 1), where the transition is determined solely by the original value of the clicked cell.

## P05-012

When the action is H (glyph 'g1') and the current value of H is 1, it flips to 0. This rule applies specifically to the 'g1' glyph, where clicking H toggles its state from 1 to 0, with no changes to neighboring cells.

## P05-013

When the action is taken on a cell with glyph 'g3' and its value is 1, it flips to 0. This rule is derived from the consistent pattern in transitions where the 8th index (button I) changes from 1 to 0 when the action is applied, indicating a direct flip based on the cell's original value and glyph.

## P05-014

Clicking a cell with glyph 'g2' flips its value from 0 to 1, leaving all other cells unchanged. This applies when the cell's original value is 0, as evidenced by the consistent flip in transitions where the first character (A) changes from 0 to 1 without affecting neighbors.

## P05-015

When a cell with glyph 'g1' is clicked, the left and down neighbors are flipped. This is determined by checking the glyph of the clicked cell (B is 'g1'), and flipping the left (A) and down (E) neighbors regardless of the clicked cell's original value.

## P05-016

When a cell with glyph 'g1' is clicked, flip the clicked cell and the cell directly below it.

## P05-017

Clicking button C (glyph g2) flips it from 0 to 1 if it is 0. The action affects only the clicked cell, flipping its value independently of neighbors. This rule applies when the cell's value is 0, as observed in all transitions where the before state is 0 and the next state is 1.

## P05-018

When the action is on a cell with glyph 'g3' and the clicked cell's value is 0, flip the clicked cell to 1 and set its right neighbor to 0 if the neighbor was 1.

## P05-019

When a button with glyph 'g3' is clicked, the cells to the right (E) and two positions to the right (F) are flipped.

## P05-020

Clicking button E (glyph g3) flips the value of E and its right neighbor F. This is determined by the observed state transitions where clicking E changes E from 0 to 1 and F from 1 to 0, consistent across examples.

## P05-021

Clicking a 'g3' glyph cell with value 0 flips the cell and its left neighbor. This rule applies when the action is on a 'g3' glyph and the cell is 0, resulting in the clicked cell and its left neighbor being set to 1.

## P05-022

When the action is 'F' (glyph 'g1') and the clicked cell is 0, the cell flips to 1, and the neighbor I (cell below) becomes 0 if it was 1, based on the neighbor_table entry for (0,1).

## P05-023

When the action is F and the clicked cell (F) is 0, flip the clicked cell (F) and its down neighbor (I). This rule applies based on the glyph g1 and the original value of F being 0, as evidenced by the transitions where F's value changes from 0 to 1 and I's value changes from 0 to 1 in all cases where F was initially 0.

## P05-024

When the action is G (glyph g2), the cell G is flipped from 0 to 1, and no other cells change, as the glyph's rule applies only to the clicked cell's state.

## P05-025

When the action is on a cell with glyph 'g1' and the cell's value is 0, it flips to 1. Neighbors remain unchanged. This rule applies to all 'g1' cells where the clicked cell is 0, as evidenced by the consistent state change in the observed transitions.

## P05-026

Clicking cell 'I' (row 3, column 3) flips its value from 0 to 1 if it was 0 before the action. The rule applies when the cell's original state is 0, resulting in a single change to the clicked cell without affecting neighbors.
