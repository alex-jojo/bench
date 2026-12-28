# L1 Skill Library

## P04-001

Clicking button A flips it from 1 to 0 if it was 1, with no changes to neighboring cells. This applies when the clicked cell's value is 1, as observed in all transitions where the action 'A' results in the first cell changing from 1 to 0 while others remain unchanged.

## P04-002

When clicking a cell with glyph 'g2' that is 1, flip the cell and its right neighbor to 0.

## P04-003

Clicking a cell with glyph 'g2' flips the cell itself and its right neighbor, as evidenced by the consistent transformation of cells B and C across all transitions, where B's value is inverted and C's value is updated based on the clicked cell's state.

## P04-004

When the action is a button with glyph 'g3' and the clicked cell is 0, flip the clicked cell and its left neighbor (B). This rule applies to the glyph 'g3' and is triggered by the clicked cell's value being 0, resulting in the clicked cell and its left neighbor flipping states.

## P04-005

When the action is 'E' (glyph 'g3') and the clicked cell is 1, the clicked cell and its up neighbor (D) are both set to 0. This rule applies based on the clicked cell's original value, flipping the cell and its up neighbor to 0 if the cell was 1.

## P04-006

When a cell with glyph 'g3' is clicked and its value is 0, it flips the left neighbor (D) and itself (E). This rule applies based on the original state of the clicked cell and its neighbors, resulting in the observed state changes across all transitions.

## P04-007

Clicking a cell with glyph 'g1' flips its value, changing it from 1 to 0 when clicked.

## P04-008

When the action is taken on a cell with glyph 'g2', flip its value. The effect is determined by the cell's original value: if it is 1, it becomes 0; if it is 0, it becomes 1. No neighbors are affected, as the stencil is self.

## P04-009

Clicking 'G' (glyph 'g1') flips its value from 1 to 0 when the cell is 1 before the action, as observed in all transitions where the before state indicates G=1. The rule applies specifically to 'G' when its value is 1, resulting in a direct flip without affecting neighbors, as no stencil rules are triggered.

## P04-010

When the action is H (glyph g2) and the value of H is 1, the next state sets H and I to 0. This is determined by the observed transitions where H and I flip from 1 to 0 when H is clicked, with the condition that H's value is 1 before the action.

## P04-011

When a button with glyph 'g2' is clicked, the clicked cell is flipped, and the neighbor to the right is flipped if the clicked cell was 1 and the neighbor was 0.

## P04-012

Clicking button 'I' (glyph g1) flips its own value from 1 to 0, regardless of its original state. The effect is determined by the glyph and the clicked cell's original value, but in this case, the rule is unconditional for the action 'I', as all transitions show the 8th index (button 'I') being flipped from 1 to 0.

## P04-013

Clicking button A (glyph 'g3') flips its state from 0 to 1. The action toggles the cell's value when it is 0, as observed in all transitions where the before state has '0' at position 0 (button A) and the next state changes it to '1'.

## P04-014

When a cell with glyph 'g2' is clicked and its original value is 0, the clicked cell flips to 1, and its right neighbor flips from 1 to 0. This rule applies specifically to glyph 'g2' and depends on the clicked cell's initial state.

## P04-015

When the action is C (glyph g3), the clicked cell is flipped (0→1 or 1→0), and the left neighbor (B) is flipped (0→1 or 1→0) based on the original state of the clicked cell and its neighbor.

## P04-016

When a cell with glyph 'g2' is clicked and its value is 0, flip the cell and the cell to its right. This rule applies to all 'g2' cells, as evidenced by the consistent effect on button B (changing B and C) across transitions where the before state has B=0 and C=0.

## P04-017

When clicking a cell with glyph 'g3', if the cell's value before the click is 0, it and its left neighbor are flipped to 1. If the cell's value is 1, only the left neighbor is flipped to 1. This rule applies to cells with glyph 'g3' regardless of their position, based on their pre-click state.

## P04-018

When the glyph is 'g3' and the clicked cell's value is 1, the clicked cell and its left neighbor are flipped. This is observed in transitions where 'E' (glyph 'g3') changes from 1 to 0 and its left neighbor 'D' flips from 0 to 1, consistent across multiple states.

## P04-019

When the action is E (glyph g3) and the clicked cell is 0, the clicked cell becomes 1 and its left neighbor (D) becomes 1.

## P04-020

Clicking cell D (glyph g1) flips the cell from 0 to 1. If the right neighbor (E) is 0, it is also flipped to 1. This rule applies when the clicked cell is 0, and the right neighbor is 0, but the observed effect in some transitions suggests ambiguity in neighbor behavior.

## P04-021

Clicking button F (glyph g2) flips its value from 0 to 1 when it is 0 before the click. This is confirmed by all transitions where the before state has 0 in position 5 (F) and the next state has 1, with no changes to neighboring cells.

## P04-022

Clicking button 'G' (glyph 'g1') toggles its value. When 'G' is pressed, its state is flipped (0→1 or 1→0), with no effect on neighbors. This rule applies universally for 'g1' glyphs, as transitions show consistent toggling of the clicked cell regardless of prior state.

## P04-023

When a button with glyph 'g2' is clicked, flip the clicked cell and its right neighbor.

## P04-024

When the action is H (glyph g2) and the clicked cell is 0, the clicked cell becomes 1 and its right neighbor (I) becomes 1. This rule applies independently of other factors, as evidenced by the state transition from 111101000 to 111101011.

## P04-025

Clicking button 'I' (glyph 'g1') flips the left neighbor (H) if the clicked cell was 0. The rule applies when the clicked cell is 0, triggering a flip of the left neighbor (H) from 0 to 1. This is determined by the glyph 'g1' and the before-state value of the clicked cell.
