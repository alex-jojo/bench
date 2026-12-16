# L1 Skill Library

## P08-001

Clicking button A (glyph 'g3') sets the values of A and B to 0 if both were 1 before the click. Otherwise, the values remain unchanged.

## P08-002

Clicking button A flips its state from 1 to 0 if it was 1, and leaves all other cells unchanged. This applies when the clicked cell (A) is 1, as observed in all transitions where the effect involves A changing from 1 to 0 while other cells remain the same.

## P08-003

Clicking button B (glyph g1) when its value is 1 flips B to 0 and flips its down neighbor E from 0 to 1. This rule applies specifically when the clicked cell is B with value 1 and the neighbor E is 0, otherwise the effect is undefined.

## P08-004

Clicking a 'g1' cell that is 1 flips it to 0, leaving all other cells unchanged.

## P08-005

When the action is C (glyph g2), the clicked cell's value is flipped (0 becomes 1, 1 becomes 0), and all other cells remain unchanged. This applies when the clicked cell's original value is either 0 or 1, as the effect consistently toggles the cell's state without affecting neighbors.

## P08-006

Clicking button D (glyph g2) when its value is 1 flips the value of the cell to its left (button C) from 1 to 0, while leaving all other cells unchanged.

## P08-007

Clicking a cell with glyph g1 causes the clicked cell to flip and the cell directly below it to be updated to the XOR of the clicked cell's original value and the neighbor's original value.

## P08-008

Clicking button E flips its value from 1 to 0 if it is currently 1, and leaves other cells unchanged.

## P08-009

Clicking a cell with glyph 'g3' that is in state 1 flips it to 0, leaving all other cells unchanged. This applies when the clicked cell's original value is 1 and its glyph is 'g3'.

## P08-010

Clicking button G changes its value from 1 to 0 when it is 1 before the click.

## P08-011

When the action is H and the before value of H is 1, flipping H and I results in their values being toggled.

## P08-012

Clicking H flips its value from 1 to 0 when it is 1, otherwise unchanged. This applies when the clicked cell (H) is 1, affecting only itself. The rule is triggered by the glyph g3 on H, and the transition depends on the clicked cell's original value.

## P08-013

When the action is 'I' (button I, glyph 'g1'), the next state is the before state with the value of I flipped (0 becomes 1, 1 becomes 0). This rule applies specifically to the 'g1' glyph when the clicked cell is I, and other cells remain unchanged.

## P08-014

When the clicked cell (A) is 0, flipping it and its neighbor (B) results in the next state. This rule applies when the clicked cell's value is 0, causing it to flip and its immediate neighbor (B) to flip regardless of its original value, based on the observed transitions where A=0 leads to A→1 and B→0 in all cases.

## P08-015

Clicking A toggles its value. When the cell A is 0, it becomes 1; if it is 1, it becomes 0. Other cells remain unchanged. This rule applies when the clicked cell is 0, as observed in all transitions where the first position (A) changes from 0 to 1 while others stay the same.

## P08-016

When the action is to click a cell with glyph 'g1' that is in state 0, the clicked cell and the cell directly below it are toggled. This rule applies when the clicked cell is 0 and the glyph is 'g1', ensuring the clicked cell becomes 1 and the cell directly below it (position 4) toggles based on its original value. The rule is specific to the glyph 'g1' and the clicked cell's state, leaving other cases unaddressed.

## P08-017

When the action is B and the value of B is 0, clicking it changes B to 1 while leaving all other cells unchanged. This rule applies when the clicked cell (B) is 0, and the effect is a direct flip of its value without affecting neighbors.

## P08-018

When the action is clicking button C and the clicked cell (C) is 0, it becomes 1. All other cells remain unchanged.

## P08-019

Clicking button D (glyph g2) when its value is 0 flips it to 1, and all other cells remain unchanged. This rule applies when the clicked cell is D and its value is 0, ensuring only D's state changes from 0 to 1 while preserving other cells.

## P08-020

Clicking a g1 button that is 0 flips the button and its down neighbor.

## P08-021

When the action is E and the value of E is 0, toggle E's value. Otherwise, leave the state unchanged.

## P08-022

When the action is clicking button F and its value is 0, set F to 1 and leave all other cells unchanged. If F is already 1, no change occurs.

## P08-023

Clicking button G changes the state of H from 0 to 1 if H was 0, and leaves other cells unchanged. This rule applies when the clicked cell (G) is 0 and its neighbor H is 0, flipping H to 1. Other conditions or states are left open.

## P08-024

When the action is clicking a cell with glyph 'g3' (like H) and the clicked cell's value is 0, the clicked cell is flipped to 1, and the right neighbor (I) is set to 0. All other cells remain unchanged. This rule applies only when the clicked cell is 0 and the glyph is 'g3'.

## P08-025

When the action is H and the clicked cell (H) is 0, toggle its value to 1. Otherwise, leave it unchanged. This rule applies specifically to the glyph g3 and matches the observed transitions where H transitions from 0 to 1 without affecting other cells.

## P08-026

Clicking button I (glyph g1) sets its value to 1 if it was 0, otherwise leaves it unchanged. Other cells remain unchanged. The rule applies when the clicked cell's value is 0, toggling it to 1, and all other cells remain the same.
