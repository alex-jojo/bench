# L1 Skill Library

## P03-001

Clicking button A (glyph g2) when its value is 1 flips it to 0, leaving all other cells unchanged.

## P03-002

When the clicked cell is a g1 glyph with value 1, flip the clicked cell, its right neighbor, and its down neighbor. If the clicked cell is 0, no change occurs. Other glyphs follow different rules.

## P03-003

When the action is clicking a button with glyph 'g1', the next state is computed by toggling the clicked cell, its right neighbor, and its down neighbor. The clicked cell's value is flipped, and the right and down neighbors are also flipped regardless of their previous state.

## P03-004

When the action is to click a cell with glyph 'g2', flip the clicked cell and its left neighbor. If the clicked cell is 1, both it and its left neighbor become 0; if the clicked cell is 0, both it and its left neighbor become 1. All other cells remain unchanged.

## P03-005

Clicking button B toggles itself, the cell to the right (C), and the cell below (E) if B is 1 and C is 0.

## P03-006

When the action is B (glyph g1) and the clicked cell is 1, flip the clicked cell and toggle the right and down neighbors. Otherwise, leave the state unchanged.

## P03-007

When the clicked cell is F (glyph g2) and its value is 1, the clicked cell flips, and its left and up neighbors are set to 0.

## P03-008

When the action is performed on a cell with glyph 'g2' and its value is 1, the clicked cell flips, the cell above flips, and the cell to the left flips. This rule applies only when the clicked cell is 1 and the glyph is 'g2', ensuring the exact changes observed in the effect.

## P03-009

Clicking button D (glyph g3) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies exclusively to D when it is 1, as evidenced by consistent transitions where only D's state changes from 1 to 0 while other cells remain unaffected.

## P03-010

When the action is clicking button E (position 4) and its value is 1, it flips to 0; all other cells remain unchanged.

## P03-011

Clicking button G (glyph g3) flips its value from 1 to 0 if it was 1 before the click; otherwise, it remains unchanged. This rule applies specifically when the clicked cell (G) is 1, and all other cells stay the same.

## P03-012

When the action is H, if the current state of H is 1 and I is 1, then set H and I to 0. Otherwise, leave them unchanged.

## P03-013

When the action is H and the before state has H as 1 and I as 0, flipping H and I results in H becoming 0 and I becoming 1, with all other cells unchanged. This rule applies only when the condition on the before state is met, otherwise the effect is not guaranteed.

## P03-014

Clicking button I (glyph 'g1') when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies specifically to the 'g1' glyph when the clicked cell is 1; other cases are left open.

## P03-015

Clicking button A (glyph g2) when its value is 0 toggles its own value, leaving all other cells unchanged. Other cases are not specified.

## P03-016

Clicking button C when its value is 1 flips itself and the left neighbor B.

## P03-017

When the action is clicking button B (glyph 'g1'), the next state is the current state with the value at position B (index 1) flipped (0 becomes 1, 1 becomes 0). This rule applies when the clicked cell is 'g1' and only affects the clicked cell itself, leaving all other cells unchanged.

## P03-018

Clicking button F (glyph g2) when its value is 1 flips itself, the left neighbor (E), and the cell above (C). The rule applies only when the clicked cell is 1, and other cases are left open.

## P03-019

Clicking a g2 cell that is 1 flips it to 0 and flips its up and left neighbors from 0 to 1.

## P03-020

When the action is C (button C) and the clicked cell is 0, it flips to 1; all other cells remain unchanged. This rule applies when the before state has the clicked cell as 0, as observed in all provided transitions where clicking C changed it from 0 to 1 without affecting other positions.

## P03-021

Clicking button D (glyph g3) toggles its own value. The rule applies when the action is D, and the next state is the same as before except the value at position D (index 3) is flipped.

## P03-022

When the action is E and the value of E is 0, flip E to 1. Other cases are left open.

## P03-023

When the action is F (button F with glyph g2), the next state is determined by flipping the value of F. If F was 0, it becomes 1; if it was 1, it becomes 0. No other cells are affected, and the rule applies unconditionally for this action.

## P03-024

Clicking button G (glyph g3) when its value is 0 flips it to 1, leaving all other cells unchanged. The rule applies only when the clicked cell (G) is 0, and other cells remain unaffected regardless of their values.

## P03-025

When the action is H and the cell's value is 0, flip it to 1; otherwise, leave it unchanged. This rule applies specifically to the 'g1' glyph and ensures only the clicked cell changes state when it was initially 0.

## P03-026

When the action is 'I' and the clicked cell's value is 0, flip it to 1. All other cells remain unchanged.
