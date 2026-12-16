# L1 Skill Library

## P02-001

When the action is clicking button A (glyph g1) and its value is 1, the next state of A becomes 0 and the next state of D becomes 0. All other cells remain unchanged.

## P02-002

Clicking button A (glyph g1) when it is 1 flips A to 0 and its down neighbor D to 1, while all other cells remain unchanged. This rule applies specifically when the clicked cell is 1, ensuring the down neighbor toggles based on the original state of A and D.

## P02-003

When the action is 'B' and the value of cell B is 1 before the click, flipping cell B and its right neighbor C (positions 1 and 2 in the state_order) from 1 to 0, while leaving other cells unchanged. This rule applies specifically to the glyph 'g3' and is conditional on the clicked cell's initial state being 1.

## P02-004

When the action is clicking a button with glyph g3 and its value is 1, the clicked cell is flipped and the right neighbor is flipped. This rule applies to all buttons with glyph g3 (B, G, I) and is triggered when the clicked cell's value is 1, ensuring the clicked cell and its right neighbor toggle states while other cells remain unchanged.

## P02-005

Clicking button C (g2) flips its value from 1 to 0, leaving all other cells unchanged, provided the clicked cell was 1 before the action. This rule applies when the clicked cell's value is 1, and only affects the clicked cell itself.

## P02-006

When button D is clicked, if its value is 1, it becomes 0; otherwise, it remains unchanged. All other cells remain the same.

## P02-007

Clicking button E (glyph g2) changes its value to 0 if it was 1, and leaves all other cells unchanged.

## P02-008

Clicking button F (g1) flips the cell itself (F) and the cell directly below it (I) to 0 if both are 1 before the click; otherwise, they remain unchanged.

## P02-009

When the action is F and the clicked cell (F) is 1, flip the clicked cell (F) and the cell I (position 8).

## P02-010

When the action is G, flip the cells G and H regardless of their previous values. This rule applies specifically to the glyph g3, as G has this glyph, and it consistently affects G and H in all observed transitions.

## P02-011

When the button G is clicked and its value is 1, flip G and flip its right neighbor H. This rule applies when the clicked cell is 1 and the glyph is g3, causing the clicked cell to toggle and the right neighbor to toggle based on the original values.

## P02-012

When the action is H and the current value of H is 1, clicking H sets it to 0. All other cells remain unchanged. This rule applies only when H is 1 before the click, as observed in all transitions where H changed from 1 to 0. If H is 0 before, the rule does not apply and the state remains unchanged.

## P02-013

When the action is performed on a cell with value 1, it flips to 0. Specifically, clicking button I (position 8) changes its value from 1 to 0 if it was 1 before the click, leaving other cells unchanged. This rule applies only when the clicked cell's value is 1, as all observed transitions show the 8th position changing from 1 to 0 while other positions remain the same.

## P02-014

When the action is 'A' and the before state's 'A' is 0, the next state's 'A' becomes 1, and all other cells remain unchanged. This rule applies specifically to the glyph 'g1' associated with button 'A', ensuring that clicking 'A' toggles its value from 0 to 1 if it was 0, leaving other cells unaffected.

## P02-015

Clicking button B (glyph g3) flips its value from 0 to 1 if it was 0, and from 1 to 0 if it was 1. The rule applies when the clicked cell is B and its value is 0, setting it to 1 and leaving other cells unchanged. If the cell was 1, it flips to 0. All other cells remain unchanged regardless of their values.

## P02-016

When the action is 'C' and the value of cell C is 0, flipping it to 1 while leaving all other cells unchanged. This rule applies specifically to button C, as its glyph 'g2' shares transition logic with other 'g2' buttons, but the observed effect is uniquely tied to the third cell's state before the action.

## P02-017

When the action is D and the clicked cell (D) is 0, it flips to 1 while all other cells remain unchanged. This applies when the glyph of D is g2 and the clicked cell's value is 0, with no other changes to the board.

## P02-018

When the action is clicking button E and the clicked cell (E) is 0, flip it to 1. All other cases are left open.

## P02-019

When the action is clicking a cell with glyph 'g1' and its value is 0, flip it to 1 and leave all other cells unchanged. If the cell is 1, no change occurs.

## P02-020

When the action is G and the value of G is 0, flip G to 1; otherwise, leave it unchanged.

## P02-021

When the action is H, the cell H is toggled. The rule applies when the clicked cell is H, flipping its value from 0 to 1 or 1 to 0, with no other changes to the board.

## P02-022

When the action is 'I' and the current value of button I is 0, flipping it to 1 produces the observed effect. The rule applies only when the clicked cell (I) is 0, leaving other cells unchanged. If I is 1, no change occurs.
