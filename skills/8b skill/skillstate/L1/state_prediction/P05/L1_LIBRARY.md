# L1 Skill Library

## P05-001

When the button A (glyph g2) is clicked and its current value is 1, it toggles to 0, leaving all other cells unchanged. If A is 0, no change occurs. The rule applies only when the clicked cell is 1, ensuring the transition from 1 to 0 while preserving other states.

## P05-002

When the action is 'B' (glyph 'g1') and its before value is 1, the next state flips the clicked cell and the cell directly below it.

## P05-003

Clicking button B (g1) when its value is 1 flips the clicked cell to 0 and flips the cell directly below it (E) to the opposite value. The rule applies only when the clicked cell is 1, ensuring the specific state changes observed in the transitions.

## P05-004

Clicking button C (glyph g2) changes its value to 0 if it was 1 before the click; otherwise, it remains unchanged. All other cells stay the same.

## P05-005

When clicking a cell with glyph g3 and its value is 1, flip the clicked cell and the cell to the right. If the clicked cell is 0, no changes occur. The cell to the right is always flipped when the clicked cell is 1, regardless of its value.

## P05-006

Clicking a button with glyph g3 (e.g., D) that is in state 1 causes the clicked cell and its right neighbor (E) to flip. This rule applies when the clicked cell's value is 1, ensuring the clicked cell and its right neighbor toggle their states, while other cells remain unchanged.

## P05-007

When the action is E and the clicked cell (E) is 1, flip the clicked cell and its right neighbor (F) to 0.

## P05-008

Clicking E flips E and its right neighbor F if E was 1 before the action, otherwise no change.

## P05-009

Clicking button F (glyph g1) when its value is 1 flips F and the cell below it (I) from 1 to 0. Other cases are left open.

## P05-010

When the action is F (glyph g1) and the clicked cell (F) is 1 and its down neighbor (I) is 0, the next state toggles F and I. Otherwise, the rule does not apply.

## P05-011

When the action is G (glyph 'g2'), the clicked cell's value is flipped. If the clicked cell was 1, it becomes 0; if it was 0, it becomes 1. All other cells remain unchanged.

## P05-012

When the action is H and the cell H is 1 before the click, clicking H changes its value to 0 while leaving all other cells unchanged. This rule applies specifically to the glyph g1, as H's glyph is g1, and the observed transitions consistently show only H's value flipping from 1 to 0 without affecting neighbors or other cells.

## P05-013

When the action is 'I' and the cell 'I' is 1, clicking it changes 'I' to 0 while leaving all other cells unchanged. This rule applies specifically to the 'g3' glyph when the clicked cell is 1, as observed in the transitions where only the last character (position 8) flips from 1 to 0 without affecting other positions.

## P05-014

Clicking button A (glyph g2) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies when the clicked cell is g2 and its before state is 0, as observed in all transitions where the first character (button A) was 0 before the action.

## P05-015

When clicking button B (glyph g1), if the value of B is 0 before the click, then B flips to 1 and E flips to 0.

## P05-016

When the action is 'B' (glyph g1), the clicked cell and the cell directly below it are flipped. The rest of the cells remain unchanged.

## P05-017

When the action is performed on button C (glyph g2), if the clicked cell is 0, it becomes 1; otherwise, it remains unchanged. All other cells remain the same.

## P05-018

When the action is clicking a button with glyph g3 and its original value is 0, the clicked cell is flipped to 1, and the cell to the right is flipped.

## P05-019

When button D is clicked and its value is 0 and the value of E is 0, flip D to 1 and E to 1.

## P05-020

When the button E is clicked and its value is 0, flip the value of E and its right neighbor F.

## P05-021

Clicking button E (glyph g3) when it is 0 and its right neighbor (F) is 0 flips both E and F to 1. This rule applies specifically to the before state where E and F are 0, and other cells remain unchanged. The effect is determined by the original values of the clicked cell and its right neighbor, with no chained interactions or boundary clipping beyond the board's limits.

## P05-022

Clicking button F (g1) when its value is 0 flips F to 1 and flips the down neighbor (I) to 0. All other cells remain unchanged.

## P05-023

When the action is F and the value of F (position 5) is 0, flip F and the cell directly below it (I, position 8) to 1.

## P05-024

Clicking button G flips its value from 0 to 1 if it was 0, and leaves it unchanged if it was 1. All other cells remain unaffected. This rule applies when the before state of G is 0, as observed in all transitions, ensuring only G changes while maintaining other cells' values.

## P05-025

When the action is H (glyph g1) and the clicked cell is 0, toggle the clicked cell. Other cases leave the state unchanged.

## P05-026

Clicking a cell with glyph 'g3' flips its own value. The rule applies when the clicked cell's original value is 0, changing it to 1, and leaves other cells unchanged. If the clicked cell was 1, it remains 1. The effect is determined solely by the clicked cell's original state, with no impact on neighbors.
