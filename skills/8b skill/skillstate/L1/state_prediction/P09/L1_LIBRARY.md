# L1 Skill Library

## P09-001

When the action is 'A' and the clicked cell (A) is 1, flip its value to 0. Other cells remain unchanged. This rule applies only when the clicked cell is 1 and matches the glyph 'g2', ensuring the first color (A) changes from 1 to 0 while preserving the rest of the board.

## P09-002

When action B is performed and the clicked cell (B) is 1, it flips to 0; all other cells remain unchanged.

## P09-003

Clicking a g1 cell that is 1 flips the clicked cell, its right neighbor, and its down neighbor.

## P09-004

When the action is D and the before state of D is 1, then set D and E to 0. All other cells remain unchanged.

## P09-005

When the action is D and the clicked cell is 1, the next state is obtained by flipping the clicked cell (D) and the cell two positions to the right (G). This rule applies when the clicked cell's value is 1, ensuring D and G flip while other cells remain unchanged.

## P09-006

Clicking a button with glyph 'g1' when its value is 1 flips it to 0. This rule applies when the clicked cell is 'g1' and its value is 1, changing it to 0 while leaving all other cells unchanged.

## P09-007

Clicking a cell with glyph 'g1' and value 1 flips the cell and the cell to the right. This rule applies when the clicked cell's original value is 1 and its glyph is 'g1', ensuring the cell and its right neighbor are toggled based on their original states.

## P09-008

When the action is E and the value of E is 1, the next state has E set to 0, and all other cells remain unchanged. This rule applies when the clicked cell (E) is 1, flipping it to 0 while preserving other values.

## P09-009

When the action is to click a button with glyph 'g2' and the clicked cell's value is 1, flip the clicked cell to 0 and leave all other cells unchanged. This rule applies specifically to the observed effect where clicking F (glyph 'g2') changed its value from 1 to 0 without affecting neighbors.

## P09-010

Clicking button G (glyph g3) flips its value from 1 to 0 when it was 1 before the click, leaving all other cells unchanged. This rule applies specifically when the clicked cell's value is 1, as evidenced by the consistent transition from 1 to 0 in the observed states, with no other changes affecting neighboring cells or other positions.

## P09-011

When the action is H and the current value of H is 1, flipping H to 0 produces the observed effect. Otherwise, no change occurs to H or other cells.

## P09-012

Clicking button I when it is 1 flips it to 0, leaving all other cells unchanged. The rule applies specifically when the clicked cell (I) is 1, and the effect is deterministic based on the original state before the click.

## P09-013

Clicking button A when its value is 0 flips it to 1, leaving all other cells unchanged. This applies when the clicked cell is A and its value is 0.

## P09-014

When the clicked cell (C) is 1, flipping it and its left neighbor (B) changes their values. The rule applies if the clicked cell is 1, causing the clicked cell and its left neighbor to flip.

## P09-015

When the action is clicking button C (glyph g2) and the clicked cell is 0, flip cells B and C. This rule applies when the clicked cell is 0, ensuring B and C toggle regardless of other cell states, as observed in all transitions where C was 0 before the action.

## P09-016

When the action is B and the value of B is 0, it becomes 1. All other cells remain unchanged.

## P09-017

When the action is clicking a g2 button that is 1, flip the clicked cell to 0, and set its up and left neighbors to 1 if they were 0. This rule applies specifically to the clicked cell's value and its adjacent neighbors, ensuring the next state reflects these changes while leaving other cells unchanged.

## P09-018

Clicking a cell with glyph g2 (such as F) when its value is 0 toggles the cell itself, the cell to its left, and the cell above it.

## P09-019

When the action is clicking a button with glyph 'g2' and the clicked cell's value is 0, flip the clicked cell and the cell directly above it. This rule applies based on the observed effect where clicking F (a 'g2' cell with value 0) changes F and the cell above it (C) from 0 to 1, while other cells remain unchanged.

## P09-020

When the action is 'C' and the clicked cell (C) is 0, flip it to 1 and leave all other cells unchanged.

## P09-021

When the clicked cell (button D) has glyph g1 and its value is 0, the next state is computed by flipping the clicked cell, its right neighbor (E), and its down neighbor (G).

## P09-022

When the action is D and the clicked cell (D) is 0, flip the clicked cell and the cell to the right (E). Other cases are left open.

## P09-023

If the clicked cell is 0 and its glyph is g1, then flip the clicked cell and the cell directly below it.

## P09-024

Clicking button D changes its value to 1 if it was 0, otherwise no change. All other cells remain unchanged.

## P09-025

When button E is 0, clicking it flips E to 1, flips F to 0, and flips H to 0, leaving all other cells unchanged.

## P09-026

When the action is to click cell E and the cell E is 0 and its right neighbor F is 1, toggle both cells E and F.

## P09-027

Clicking button F (glyph g2) when its value is 1 flips itself and its left neighbor E, while leaving all other cells unchanged.

## P09-028

When the action is clicking button E and the value of E is 0, the next state is obtained by toggling E and its down neighbor H. This rule applies when the clicked cell (E) is 0, ensuring the specific changes to E and H as observed in the transitions.

## P09-029

When the action is 'F' and the clicked cell is 0, flip the clicked cell and its left neighbor. If the clicked cell is 1, no change occurs. This rule applies when the glyph is 'g2' and the clicked cell's value is 0, affecting the cell and its left neighbor by toggling their states from 0 to 1.

## P09-030

Clicking button E (glyph g1) flips its value from 0 to 1 if it was 0 before the click. The rule applies when the clicked cell is 0, and leaves other cells unchanged. If the cell was 1, the rule does not apply and the state remains unchanged.

## P09-031

Clicking a 'g2' button with value 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically when the clicked cell's original value is 0 and its glyph is 'g2', ensuring only the clicked cell changes state while others remain unaffected.

## P09-032

Clicking a 'g3' button flips the clicked cell. When the action is 'G', if the clicked cell (position 6) is 0, it becomes 1; if it is 1, it becomes 0. All other cells remain unchanged.

## P09-033

When the action is H and the clicked cell (H) is 0, flip it to 1 and leave all other cells unchanged. This rule applies only when the clicked cell's value is 0, as clicking a 1 would trigger different behavior not observed in the transitions.

## P09-034

Clicking button I (g1) toggles its state from 0 to 1 when it is 0 before the click, leaving other cells unchanged. The rule applies if the clicked cell is 0, and the next state is determined by flipping its value.
