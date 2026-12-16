# L1 Skill Library

## P04-001

Clicking button A (glyph g3) changes its value from 1 to 0 if it was 1, and leaves other cells unchanged.

## P04-002

Clicking button B (glyph g2) when its value is 1 changes B and C to 0, leaving other cells unchanged.

## P04-003

When the action is clicking button B (glyph g2) and the clicked cell is 1, it flips the clicked cell to 0 and sets the right neighbor (C) to 1. Other cases are left open.

## P04-004

Clicking a g3 button that is 0 flips it to 1 and flips its left neighbor to 0.

## P04-005

When clicking button E (glyph g3), if the value of E is 1 before the click, flip cells D and E to 0. Other cells remain unchanged.

## P04-006

When the action is clicking button E (glyph g3) and the clicked cell's value is 0, the next state is computed by flipping the clicked cell (E) and its left neighbor (D). This rule applies when the clicked cell is 0, and other cases are left open.

## P04-007

When the action is D (glyph g1) and the clicked cell is 1, it becomes 0. Otherwise, the cell remains unchanged. This rule applies specifically to the clicked cell D, flipping its value from 1 to 0 when activated, with no changes to other cells.

## P04-008

Clicking button F (glyph g2) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies when the clicked cell is F and its original value is 1, as observed in all transitions where the fifth position (F) changes from 1 to 0 while other positions remain consistent.

## P04-009

When the action is clicking a g1 cell (like G) and the cell's value is 1, the cell becomes 0. All other cells remain unchanged.

## P04-010

When the action is H and the value of H is 1, flipping H and I to 0; otherwise, no change.

## P04-011

Clicking button H flips its value and the value of button I if H is 1 and I is 0, otherwise leaving all cells unchanged.

## P04-012

Clicking button I (glyph g1) changes its value from 1 to 0 if it was 1 before, leaving other cells unchanged. This rule applies when the clicked cell is 1 and matches the observed effect of toggling I's state while preserving other cells.

## P04-013

Clicking button A (glyph g3) flips its value from 0 to 1 when it is 0, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 0, as evidenced by the consistent transition from 0 to 1 in the first position across all observed cases, with no changes to other cells.

## P04-014

Clicking a g2 cell with value 0 flips the cell to 1 and toggles the right neighbor's value.

## P04-015

When the action is clicking button C and its value is 1, flip the cell itself and the cell to the left (B).

## P04-016

When the action 'B' is performed, if the clicked cell (B) is 0, then the clicked cell (B) and its right neighbor (C) are set to 1. If the clicked cell (B) is 1, no change occurs. This rule applies based on the original board state before the click, ensuring that only the clicked cell and its right neighbor are updated simultaneously.

## P04-017

When the cell C is 0, clicking it flips C and its left neighbor B to 1. This rule applies when the action is C and the before state of C is 0, changing both C and B from 0 to 1 while leaving other cells unchanged.

## P04-018

When the action is E and the cell E is 1, flip the cell E and its left neighbor D.

## P04-019

When clicking button E with a value of 0, flip the cell itself and its left neighbor D.

## P04-020

When the action is D, the next state of D is flipped (0 becomes 1 and 1 becomes 0), and all other cells remain unchanged.

## P04-021

Clicking button F (glyph g2) toggles its value from 0 to 1 when it is 0, leaving all other cells unchanged. The rule applies only when the clicked cell is 0, and other cells remain unaffected regardless of their state.

## P04-022

When the action is 'G' and the cell G is 0, flip G to 1 and leave all other cells unchanged.

## P04-023

When the action is H (glyph g2), the next state is computed by flipping the clicked cell (H) and its right neighbor (I).

## P04-024

Clicking button H (glyph g2) when its value is 0 flips the clicked cell and its right neighbor. This rule applies when the action is H and the before state of H is 0, leading to the specific changes observed in the effect.

## P04-025

When the action is 'I' and the current value of button I is 0, the next state sets I to 1 while leaving all other cells unchanged. This rule applies specifically to the case where the clicked cell (I) is 0, and other scenarios are left open.
