# L1 Skill Library

## P01-001

When the action is clicking a button with glyph 'g3' and the clicked cell's value is 1, flip the clicked cell and its left neighbor.

## P01-002

Clicking button A flips its value from 1 to 0 if it was 1 before the click; otherwise, it remains unchanged. All other cells stay the same.

## P01-003

When the action is clicking button C and its value is 1, the next state is computed by flipping the value of C and its left neighbor B. This rule applies when the clicked cell (C) is 1, and it directly affects the clicked cell and its left neighbor, changing their values from 1 to 0 while leaving other cells unchanged.

## P01-004

Clicking button D (glyph g3) toggles its own value. When the clicked cell (D) is 1, it becomes 0; when it is 0, it becomes 1. All other cells remain unchanged. This rule applies specifically to glyph g3 and is triggered only when the action is D, with the condition that the clicked cell's value is 1, as all observed transitions show D changing from 1 to 0.

## P01-005

When the action is clicking E and the cell E is 1, flip the cell E and its right neighbor F.

## P01-006

When the action is to click E (glyph g2), the next state is computed by flipping the clicked cell (E) and the cell to its right (F). This rule applies regardless of the current state of E and F, as all observed transitions show E and F flipping upon clicking E.

## P01-007

When the action is F (button F, glyph g2) and the clicked cell's value is 1, it flips to 0 while all other cells remain unchanged. This rule applies specifically to the condition where the clicked cell is 1, as evidenced by the consistent transition from 1 to 0 in the observed examples, with no other changes to the board state.

## P01-008

When the action is G (glyph g2) and the original value of G is 1, the next state of G and its right neighbor H are set to 0. Otherwise, they remain unchanged.

## P01-009

Clicking button G (glyph g2) when it is 1 flips the cell itself and the neighbor to the right (H), changing G to 0 and H to 1.

## P01-010

Clicking button H (glyph g1) flips its value if it was 1, otherwise leaves it unchanged.

## P01-011

Clicking button I (glyph g1) when its value is 1 flips it to 0 and leaves all other cells unchanged. This rule applies when the clicked cell is 1, as observed in all transitions where I transitions from 1 to 0 without affecting neighboring cells.

## P01-012

When the action is B (glyph g3) and the clicked cell's value is 1, the clicked cell becomes 0 and the left neighbor becomes 1. Otherwise, the state remains unchanged.

## P01-013

Clicking button A (glyph g1) changes its value to 1 if it was 0, otherwise leaves it unchanged. This applies when the clicked cell is 0, as all observed transitions show the first position (A) flipping from 0 to 1 without affecting other cells.

## P01-014

When clicking a button with glyph 'g3', toggle the clicked cell and the cell to the left. If the clicked cell is 1, flip it to 0 and the left cell from 0 to 1; if the clicked cell is 0, flip it to 1 and the left cell from 1 to 0. All other cases are unchanged.

## P01-015

Clicking button B (g3) when it is 0 changes it to 1, leaving all other cells unchanged.

## P01-016

When the action is 'C' and the clicked cell (button C) is 0, flipping it to 1 and leaving all other cells unchanged. This rule applies specifically to button C, as its glyph 'g3' may share rules with other buttons, but the observed transitions show only C's value changes. Other cases are left open.

## P01-017

Clicking button D (glyph g3) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies only when the clicked cell is 0; other cases are left open.

## P01-018

When the action is E and the clicked cell is 0, set the cell to 1. Otherwise, leave it unchanged.

## P01-019

When the action is 'F' and the clicked cell is 0, it becomes 1; all other cells remain unchanged. This rule applies specifically to button F, which has glyph g2, and is triggered when the cell's value is 0 before the action.

## P01-020

When the action is G and the current value of G is 0, flipping it to 1. Other cases are left open.

## P01-021

Clicking button H toggles its value from 0 to 1 when it is 0, leaving other cells unchanged. The rule applies only when H is 0, and all other cells remain the same regardless of their values.

## P01-022

Clicking button I (glyph g1) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 0 and matches the observed transitions where only the 8th position (I) changes from 0 to 1, while other cells remain unaffected.
