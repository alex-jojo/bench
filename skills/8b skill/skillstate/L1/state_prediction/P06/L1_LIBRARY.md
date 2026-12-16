# L1 Skill Library

## P06-001

When action A is performed and the clicked cell (A) is 1, it flips to 0, leaving all other cells unchanged. This rule applies when the before state of A is 1, as observed in all provided transitions where only A changes from 1 to 0 without affecting neighbors.

## P06-002

When the action is 'C' (button with glyph 'g2') and the clicked cell (C) is 1 and its left neighbor (B) is 1, the next state toggles both B and C to 0. Otherwise, the rule does not apply.

## P06-003

When clicking button C (glyph g2) and its value is 0, flip the left neighbor (B) and itself (C).

## P06-004

When the action is 'B' and the value of cell B is 1, it becomes 0; all other cells remain unchanged. This rule applies specifically to the glyph 'g3' and is triggered only when the clicked cell's value is 1.

## P06-005

When the action is clicking D and the value of D is 1, toggle D to 0. This rule applies when the clicked cell (D) is 1, causing it to flip to 0, while all other cells remain unchanged. The shared condition is that the clicked cell D is 1, and the effect is a direct toggle of D's value.

## P06-006

Clicking E (glyph g1) when it is 1 flips E, F, and H. The rule applies when the clicked cell (E) is 1, causing it and its right (F) and down (H) neighbors to toggle their values.

## P06-007

Clicking a g2 cell that is 0 flips itself, the cell above, and the cell to the left.

## P06-008

When the clicked cell is E (glyph g1) and its value is 1, flip itself, its right neighbor (F), and its down neighbor (H).

## P06-009

Clicking a cell with glyph 'g1' flips the cell itself and flips its right and down neighbors.

## P06-010

When the action is H (glyph g2) and the clicked cell is 0, flip the clicked cell, its up neighbor (E), and its left neighbor (G).

## P06-011

Clicking button F (g3) flips its value from 1 to 0 when it is 1, leaving all other cells unchanged. The rule applies only when the clicked cell (F) is 1 before the action, as evidenced by all transitions showing F as 1 in the before state and flipping to 0 in the next state while other cells remain constant.

## P06-012

Clicking button G (g1) when its value is 1 sets both G and H to 0, while all other cells remain unchanged. This rule applies specifically when the clicked cell (G) is 1, and the affected neighbors (H) are modified based on the original values before the action.

## P06-013

When the action is clicking a cell with glyph 'g1', the next state is computed by flipping the clicked cell and its right neighbor. The condition is that the clicked cell's glyph is 'g1', and the update applies only if the original value of the clicked cell is 1. If the original value is 0, the cell remains unchanged, and the right neighbor is flipped regardless. Other cases are left open.

## P06-014

Clicking button 'I' (glyph 'g1') flips its value from 1 to 0 if it was 1 before the click, leaving all other cells unchanged. This rule applies when the clicked cell's original value is 1, as evidenced by the consistent transition from '1' to '0' in the last position across all observed cases, while other positions remain identical.

## P06-015

When the action is clicking button A (glyph g2), if the clicked cell's value is 0, flip it to 1. All other cells remain unchanged.

## P06-016

When the clicked cell is g2 and its value is 1, flip the cell and its left neighbor.

## P06-017

When the action is clicking button C (glyph 'g2') and its value is 0, the next state is computed by flipping the clicked cell (C) and its left neighbor (B). This rule applies when the clicked cell is 0 and the glyph is 'g2', ensuring the specific changes observed in the transitions.

## P06-018

When the action is B and the value of B is 0, set B to 1 and leave all other cells unchanged.

## P06-019

Clicking button D (glyph g3) flips its value to 1 if it was 0 before the click, leaving all other cells unchanged. This rule applies when the clicked cell (D) is 0, as evidenced by the consistent transition from 0 to 1 in the fourth position across all observed examples, while other cells remain unaffected.

## P06-020

Clicking a cell with glyph 'g1' flips the clicked cell, its right neighbor, and its down neighbor. The condition is that the clicked cell has glyph 'g1', and the update is to flip these three cells regardless of their prior values.

## P06-021

Clicking a g2 cell with value 1 flips the cell, the cell above, and the cell to the left.

## P06-022

When the clicked cell is g2 and its value is 0, flip it to 1, and for each of the up and left neighbors, set their value based on the neighbor_table entries for (0, neighbor's original value). If the neighbor was 0, set to 1; if the neighbor was 1, set to 0. Other cases are left open.

## P06-023

When clicking button E and its value is 0, flip E, the right neighbor (F), and the down neighbor (H).

## P06-024

When the clicked cell is H (glyph g2) with value 1, flip the clicked cell and flip its up (E) and left (G) neighbors. Otherwise, leave the state unchanged.

## P06-025

When the action is H and the before value of H is 0, the next state is computed by flipping H, its up neighbor E, and left neighbor G. This rule applies specifically to the glyph g2 when the clicked cell is 0, ensuring the changes to positions 4 (E), 6 (G), and 7 (H) as observed.

## P06-026

Clicking button F (g1) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically when the clicked cell is F and its pre-click value is 0, with no other conditions affecting the outcome.

## P06-027

When the action is G (glyph g1) and the clicked cell's value is 0, flip the clicked cell and its right neighbor. Otherwise, leave the state unchanged.

## P06-028

When clicking a cell with glyph g1, flip the clicked cell and its right neighbor. The condition is that the clicked cell's value is either 0 or 1, and the effect is to toggle both the clicked cell and its right neighbor regardless of their prior states.

## P06-029

Clicking button I (glyph g1) when it is 0 flips it to 1, leaving all other cells unchanged.
