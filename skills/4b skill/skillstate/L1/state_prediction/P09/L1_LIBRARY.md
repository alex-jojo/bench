# L1 Skill Library

## P09-001

Clicking a 'g2' glyph toggles the clicked cell's value. When the cell is 1, it becomes 0; when 0, it becomes 1. This rule applies to button A (glyph 'g2') and is confirmed by transitions where the first character (A) flips from 1 to 0 in all cases, consistent with the glyph's effect.

## P09-002

Clicking button B (glyph g3) flips its value from 1 to 0 when it is 1, with no changes to other cells. This is determined by the consistent transition where B's state changes from 1 to 0 in all observed cases, while other cells remain unchanged, indicating the action solely affects the clicked cell's value.

## P09-003

When the action is D (glyph g1) and the clicked cell is 1, the clicked cell flips to 0, and its right (E) and right_right (F) neighbors are set to 0 based on the neighbor_table entry for (1,1).

## P09-004

When the action is 'D' (glyph 'g1') and the clicked cell is 1, flip the cell and its right neighbor (E).

## P09-005

When the action is 'D' (glyph 'g1') and the clicked cell's value is 1, the clicked cell and its neighbors (E and G) are set to 0.

## P09-006

Clicking button D (glyph g1) flips its value from 1 to 0 when the before state has the clicked cell as 1. The rule applies to glyph g1 with a self-stencil, changing only the clicked cell's value.

## P09-007

When clicking a cell with glyph 'g1' and original value 1, flip the clicked cell and its right neighbor. This rule applies to the action 'E' in the observed effect, where clicking 'E' (original value 1) changes 'E' and 'F' from 1 to 0.

## P09-008

When the action is on a cell with glyph 'g1' and the clicked cell is 1, it flips to 0. The rule applies to the clicked cell only, with no changes to neighbors, based on the observed transitions where the 5th position (index 4) in the state changes from 1 to 0 when the before state is '111010001', '011110001', '010110000', and '010110101'.

## P09-009

When clicking a cell with glyph 'g2' that is currently '1', it flips to '0', and no neighbors are modified. This rule applies specifically to the action 'F' in the given state, where the cell's value transitions from 1 to 0 without affecting adjacent cells.

## P09-010

Clicking a cell with glyph 'g3' that is 1 changes it to 0. This rule applies when the cell's value is 1 before the click, regardless of neighboring cells, as the effect is purely a flip of the clicked cell itself.

## P09-011

Clicking a cell with glyph 'g3' changes its value from 1 to 0 if it was 1 before the click. If the cell was 0, it remains 0.

## P09-012

Clicking button 'I' (glyph 'g1') flips its value from 1 to 0 if it was 1 before the click. This is confirmed by the transitions where the 8th index (corresponding to 'I') changes from 1 to 0 in all cases, indicating a direct flip when the cell is 1. The rule applies to 'g1' glyphs, but only when the clicked cell is 1, as shown in the observed effects.

## P09-013

Clicking a 'g2' glyph cell with value 0 flips it to 1, leaving other cells unchanged. This rule applies to 'A' as it transitions 0→1 when clicked, consistent across all provided examples where the glyph is 'g2' and the cell is 0 before the action.

## P09-014

When clicking a cell with glyph 'g2' and a value of 1, the cell and its left neighbor flip.

## P09-015

When the clicked cell has glyph 'g2' and is 0 before the click, flip the clicked cell and its left neighbor. This rule applies to cells with the same glyph, and the effect is determined by the clicked cell's value and its immediate left neighbor.

## P09-016

Clicking button B flips its value from 0 to 1 if it is 0, with no changes to neighboring cells. This is confirmed by all transitions where the before state for B is 0 and the next state is 1, with other cells unchanged. The rule applies specifically to the glyph 'g3' on cell B, where the action triggers a flip based on the original value.

## P09-017

When clicking a cell with glyph 'g2' and the clicked cell's value is 1, the cell is flipped to 0, and its up and left neighbors are flipped. This rule applies to the action 'F' in the given state, resulting in the observed changes to cells C, E, and F.

## P09-018

When a button with glyph 'g2' is clicked and its value is 0, the clicked cell, its up neighbor, and its left neighbor are flipped to 1.

## P09-019

When a button with glyph 'g2' is clicked, flip the clicked cell and the cell above it. This rule applies to all 'g2' buttons, where the clicked cell and its direct upper neighbor are toggled (0 becomes 1 and 1 becomes 0) based on the original board state before the action.

## P09-020

When the glyph is 'g2' and the clicked cell is 0, it flips to 1. No neighbors are affected.

## P09-021

When the clicked cell (D) is 0, it is flipped to 1, and its right (E) and down (G) neighbors are set to 0. This rule applies to glyph 'g1' when the clicked cell's value is 0, producing the observed state changes in the transitions.

## P09-022

Clicking button D (glyph g1) flips its value from 0 to 1 and sets its right neighbor (E) from 1 to 0 when the clicked cell is 0. This rule applies specifically to glyph g1 and the 'right' stencil, where the clicked cell's value determines its flip, and the neighbor's value is overwritten based on the (0,1) entry in the neighbor_table.

## P09-023

When a cell with glyph g1 is clicked and its original value is 0, the clicked cell flips from 0 to 1, and the cell directly below (if within bounds) flips from 1 to 0.

## P09-024

When the action is performed on a cell with glyph 'g1' and the cell's value is 0, it flips to 1. The next state matches the before state except the clicked cell is updated to 1, with no changes to neighbors.

## P09-025

When the action is E (glyph g1) and the clicked cell is 0, the cell flips to 1, and its lower (H) and right (F) neighbors flip from 1 to 0, based on the observed state transitions where E's 0 value triggers this specific pattern of neighbor updates.

## P09-026

Clicking button E (glyph g1) flips the cell to the left (D) if it is 0, and flips the cell itself (E) if it is 1. This rule is tested on the before state's value of E, with D and E updated based on their original values and the clicked value.

## P09-027

When clicking a 'g2' glyph cell with a value of 1, the clicked cell and its left neighbor (E) flip states. This is confirmed by the transitions where 'F' (g2) changes from 1 to 0 and E changes from 0 to 1 in both examples, matching the rule's condition and effect.

## P09-028

When the action is E (glyph g1) and the clicked cell is 0, the next state flips E to 1 and the down-left neighbor (G) to 0, based on the neighbor_table entry for (0,1) which results in 0.

## P09-029

When the action is 'F' and the clicked cell (F) is 0, the next state flips F and its left neighbor (E) to 1. This rule applies based on the clicked cell's value before the action, with the effect determined by the original state of the clicked cell and its immediate left neighbor.

## P09-030

When the action is 'E' (glyph 'g1') and the cell's value is 0, it flips to 1. The rule applies to all g1 buttons, where clicking a 0-cell toggles it to 1 without affecting neighbors, based on the original state.

## P09-031

Clicking a cell with glyph 'g2' when it is 0 flips it to 1, with no changes to neighbors. This rule applies when the action targets a 'g2' glyph cell in state 0, producing a state_diff where only the clicked cell changes from 0 to 1.

## P09-032

Clicking a button with glyph 'g3' flips its own value. When the action is 'G' (glyph 'g3'), the cell's state is toggled (0→1 or 1→0) independently of neighbors, as observed in all transitions where the 6th position (G) changes while others remain unchanged.

## P09-033

Clicking button H (glyph g3) when it is 0 before the action changes it to 1. No neighbors are affected, as all transitions show only H changing from 0 to 1, with no other cells modified in the observed effects.

## P09-034

Clicking a button with glyph 'g1' toggles its value. When the glyph is 'g1', the cell's state flips (0→1 or 1→0) independently of neighbors, as all transitions in the observed effect only modify the clicked cell's value.
