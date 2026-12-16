# L1 Skill Library

## P11-001

When the action is clicking a button with glyph 'g3', the next state is computed by flipping the clicked cell and its right neighbor. This rule applies if the clicked cell's glyph is 'g3', ensuring the clicked cell and its right neighbor are toggled regardless of other cells' states.

## P11-002

When the action is on a 'g3' glyph and the clicked cell's value is 1, flip the clicked cell to 0; all other cells remain unchanged.

## P11-003

When the action is clicking a cell with glyph 'g1' and its value is 1, the next state toggles the clicked cell and the cell directly below it. Otherwise, the rule does not apply.

## P11-004

Clicking button B (glyph g1) flips its value from 1 to 0 if it was 1 before the click. Other cells remain unchanged. This rule applies when the clicked cell is 1; if it is 0, no change occurs.

## P11-005

When the action is 'C' and the value of C is 1, flip C to 0 and leave all other cells unchanged.

## P11-006

Clicking button D (glyph g2) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies when the clicked cell is D and its before-state value is 1, as observed in all transitions where D transitions from 1 to 0 without affecting neighbors.

## P11-007

Clicking a cell with glyph 'g2' flips its value. When the clicked cell is 'E' (glyph 'g2'), the next state is computed by flipping the value of 'E' (position 4) from 1 to 0, leaving all other cells unchanged. This rule applies only when the clicked cell has glyph 'g2' and its value is 1, as observed in the transitions.

## P11-008

When the action is clicking button F (glyph g1) and the clicked cell's value is 1, flip the clicked cell and the cell directly below it (I). Otherwise, leave the state unchanged.

## P11-009

When the action is F (glyph 'g1') and the cell F is 1, the cell F becomes 0. Other cases are left open.

## P11-010

Clicking button G (glyph g1) flips its state from 1 to 0 when it is 1, leaving all other cells unchanged. The rule applies specifically when the clicked cell (G) is 1 before the action, as observed in all provided transitions where G transitions from 1 to 0 without affecting other cells.

## P11-011

When the action is H (glyph g3) and the clicked cell is 1, the next state toggles the clicked cell and the cell to the right (I). Other cases are left open.

## P11-012

When the action is H and the current value of H is 1, the next state of H becomes 0 while all other cells remain unchanged. This rule applies specifically to the clicked cell H when it is in state 1, toggling it to 0 without affecting neighboring cells or other positions.

## P11-013

Clicking button I (glyph g3) changes its state from 1 to 0 if it was 1 before the click; otherwise, it remains unchanged. All other cells stay the same.

## P11-014

When the action is clicking button A, if the value of A is 0 and the value of B is 1, then flip A and B. All other cases are left unchanged.

## P11-015

Clicking a cell with glyph g3 toggles its own state. If the clicked cell is 0, it becomes 1; if it is 1, it becomes 0. All other cells remain unchanged.

## P11-016

Clicking button B (glyph g1) flips its value from 0 to 1. When the original value of B is 0, it changes to 1; otherwise, no change. This rule applies independently of other cells, as observed in transitions where only B's state alters, aligning with the effect's single change at /colors/1.

## P11-017

Clicking button C (glyph g2) toggles its value from 0 to 1 when it is 0. If the cell is 1, no change occurs. Only the clicked cell updates; neighbors remain unchanged. This rule applies exclusively when the clicked cell is 0 and has glyph g2.

## P11-018

When the action is clicking button D (glyph g2) and the current value of D is 0, flip D to 1. Otherwise, leave the state unchanged.

## P11-019

When the action is clicking a cell with glyph 'g2', the next state is the original state with that cell flipped. This rule applies when the clicked cell's glyph is 'g2', and the change is only to the clicked cell itself, toggling its value from 0 to 1 or 1 to 0, with no effect on neighboring cells.

## P11-020

When the action is F and the clicked cell (F) is 0, toggling F and I occurs. This rule applies when the clicked cell's value is 0 and the neighbor I is 0, leading to both F and I changing to 1. Other conditions or variations are left open, as the observed effect depends on specific before states not fully generalized here.

## P11-021

When the action is F and the cell F is 0, it becomes 1; other cells remain unchanged. This rule applies when the clicked cell (F) is 0, ensuring it flips to 1 while preserving all other values.

## P11-022

When the action is G and the clicked cell (position 6) is 0, flipping it to 1 and leaving other cells unchanged. If the clicked cell is 1, the rule is not specified here.

## P11-023

When the action is H and the clicked cell (H) is 0 and its right neighbor (I) is 1, the next state flips H to 1 and I to 0, leaving other cells unchanged. Otherwise, the effect is undefined.

## P11-024

Clicking H (glyph g3) when its value is 0 flips it to 1, and all other cells remain unchanged. This applies when the before state of H is 0.

## P11-025

When the action is 'I', the next state of the 8th position (button I) is 1 - its current value. All other cells remain unchanged.
