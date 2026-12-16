# L1 Skill Library

## P07-001

When the action is on a button with glyph 'g2' and the before state of that button is 1, the clicked cell and its right neighbor are flipped to 0.

## P07-002

Clicking button A (glyph 'g2') flips its value from 1 to 0 if it was 1, and leaves all other cells unchanged. This applies when the clicked cell's value is 1, as evidenced by the consistent transition of the first character from '1' to '0' in all observed cases, while other positions remain unaffected.

## P07-003

When the action is 'B' and the value of 'B' is 1, flipping it to 0 with no other changes.

## P07-004

When the action 'C' (glyph g1) is performed on a cell with value 1, it flips to 0, and all other cells remain unchanged. This rule applies specifically when the clicked cell (position 2 in the state string) is 1, as evidenced by the consistent transition from 1 to 0 in the third position across all observed examples, while other bits stay the same.

## P07-005

When the action is D and the cell D is 1, the next state of D becomes 0, and all other cells remain unchanged.

## P07-006

Clicking button E (glyph g3) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 1, as demonstrated by the transitions where E transitions from 1 to 0 without affecting neighbors.

## P07-007

When the action is F and the value of F is 1 before the click, the value of F becomes 0, and all other cells remain unchanged.

## P07-008

Clicking button G (glyph g1) changes its value to 0 if it was 1, leaving all other cells unchanged. This applies when the clicked cell (G) is 1, as observed in all transitions where G transitions from 1 to 0 while other positions remain identical.

## P07-009

When the action is H and the value of H is 1, flip H and its right neighbor I.

## P07-010

Clicking button H (glyph g2) changes its value from 1 to 0 when it is 1 before the action, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 1, as evidenced by the consistent transition from 1 to 0 in the 8th position (H) across all examples, while other positions remain unaffected.

## P07-011

When the action is 'I' and the before state of button 'I' is '1', flip its value to '0'; all other cells remain unchanged.

## P07-012

Clicking button B (glyph g3) flips the value of A and B if B was originally 1. When B is 1, A flips from 0 to 1 and B flips from 1 to 0. Other cases remain unchanged. The first transition may be an exception due to inconsistent state changes, but the pattern holds for the majority of examples.

## P07-013

When the clicked cell is 0 and has glyph 'g3', the clicked cell and its left neighbor are set to 1.

## P07-014

Clicking button A (glyph g2) toggles its own value from 0 to 1 when it was 0 before the click, leaving all other cells unchanged. This rule applies specifically when the clicked cell (A) is 0, as observed in the transitions where the first state bit flips from 0 to 1 while others remain the same. Other cases are left open.

## P07-015

When the action is clicking a button with glyph 'g3' that is 0 before the click, the next state is the same as the current state except that the clicked cell is flipped to 1. Other cases are left open.

## P07-016

When the action is 'C' and the value of button C is 0, flip it to 1; otherwise, leave it unchanged.

## P07-017

When clicking button E (glyph g3) with a value of 1, flip the cell itself and its left neighbor (D). This rule applies when the clicked cell is 1 and the glyph is g3, ensuring the clicked cell and its left neighbor toggle values while other cells remain unchanged.

## P07-018

When the action is E and the clicked cell (E) is 0, flip E and its left neighbor D to 1. This rule applies only when the clicked cell's original value is 0, ensuring the effect of changing E and D from 0 to 1 while leaving other cells unchanged.

## P07-019

When the action is clicking button D and the value of D is 0, the next state flips D to 1 while leaving all other cells unchanged. This rule applies specifically when D is 0, as observed in all transitions where the fourth position (D) changes from 0 to 1, with no other cells affected.

## P07-020

Clicking a 'g3' button that is 0 flips it to 1, leaving all other cells unchanged.

## P07-021

Clicking button F (position 5) changes its value from 0 to 1 when it is 0, leaving all other cells unchanged. This rule applies specifically when the clicked cell is F and its value is 0, as evidenced by the consistent transition from 0 to 1 in the fifth position across all observed cases, while other positions remain unaffected.

## P07-022

Clicking button G toggles its value from 0 to 1 if it was 0; otherwise, no change. Only the cell G is affected, and other cells remain unchanged.

## P07-023

Clicking a button with glyph 'g2' (like H) flips the clicked cell from 0 to 1 and flips the cell to the right (I) from 1 to 0, provided the clicked cell was 0 and the neighbor was 1. This applies when the clicked cell is 0 and its right neighbor is 1, ensuring the next state reflects these flips while leaving other cells unchanged.

## P07-024

Clicking button H (glyph g2) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically to H's state when it is 0, as demonstrated by the transitions where the 7th position (H) changes from 0 to 1 while other cells remain unaffected.

## P07-025

When the action is 'I' and the current value of button I is 0, it becomes 1; otherwise, it remains unchanged. This rule applies specifically to button I with glyph 'g1', toggling its state based on its pre-click value without affecting other cells.
