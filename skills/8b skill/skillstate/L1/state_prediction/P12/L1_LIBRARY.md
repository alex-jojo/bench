# L1 Skill Library

## P12-001

When the clicked cell has glyph 'g2', flip the clicked cell and the cell above it.

## P12-002

Clicking a cell with glyph 'g2' (like A) flips its value from 1 to 0 if it was 1 before, otherwise leaves it unchanged. Other cells remain unaffected. The rule applies only when the clicked cell's value is 1, ensuring the transition from '1' to '0' for that cell while preserving others.

## P12-003

Clicking a cell with glyph g2 and value 1 toggles itself, its left, and up neighbors.

## P12-004

Clicking a g1 cell that is 1 flips it to 0 and sets its right and below neighbors to 1. If the clicked cell is 0, no changes occur. The rule applies only when the clicked cell's value is 1, and other cases are left open.

## P12-005

Clicking a g1 button that is 1 flips the clicked cell to 0 and toggles the right neighbor cell.

## P12-006

When the clicked cell is 'g1' and its original value is 1, flip the clicked cell and the cell directly below it. Otherwise, leave the state unchanged.

## P12-007

Clicking button C (glyph g3) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies when the clicked cell is 1, as observed in all transitions where the third position (C) changes from 1 to 0 while other cells remain the same.

## P12-008

When the clicked cell E has value 1 and its glyph is g2, the next state flips the clicked cell and its left neighbor D. This rule applies when the clicked cell is 1, toggling both the clicked cell and its left neighbor regardless of their original values, while keeping other cells unchanged.

## P12-009

When the action is E and the value of E is 1, flipping E changes it to 0, while all other cells remain unchanged. If E is 0, no change occurs.

## P12-010

When the action is to click a button with glyph g1, the next state is computed by flipping the clicked cell and the cell directly below it. If the cell below is out of bounds, it remains unchanged. The clicked cell's value is flipped, and the cell below is flipped if it exists.

## P12-011

Clicking button F toggles its value from 1 to 0 when it was 1 before the action; other cells remain unchanged. The rule applies only when F is 1 in the before state, flipping it to 0 and leaving all other cells unchanged.

## P12-012

Clicking button G (glyph 'g3') when its value is 1 flips it to 0. If the clicked cell is 'g3' and its value is 1, the next state is the same as the current state except the clicked cell is set to 0. Other cases are left open.

## P12-013

When the action is clicking button H (glyph g3) and the cell's value before the click is 1, the next state of H becomes 0. All other cells remain unchanged.

## P12-014

Clicking button I (glyph g1) flips its value from 1 to 0 if it was 1 before the click. All other cells remain unchanged.

## P12-015

When the action is to click a button with glyph 'g2', the effect is to flip the clicked cell and the cell directly above it. This rule applies when the clicked cell is 'g2', and the cells to be flipped are the clicked cell and its top neighbor, with all other cells remaining unchanged.

## P12-016

When the action is 'A' and the clicked cell (A) is 0, flip it to 1 and leave all other cells unchanged. If the clicked cell is 1, no change occurs. This rule applies specifically to button A with glyph 'g2'.

## P12-017

When the clicked cell is 0, clicking it flips itself and its right and down neighbors.

## P12-018

When the action is clicking button B (glyph g1) and the value of B is 0, flipping B and its adjacent cell C occurs. The rule applies when B is 0, causing B to toggle to 1 and C to toggle to 0, while all other cells remain unchanged.

## P12-019

Clicking button B (glyph g1) when its value is 0 flips B and E. The rule applies if the clicked cell (B) is 0, flipping itself and the cell at position E (index 4). Other conditions are left open.

## P12-020

Clicking button E when it is 0 causes itself, its left neighbor (B), and its up neighbor (D) to flip. Other cells remain unchanged.

## P12-021

Clicking button E (glyph g2) when its value is 0 flips E and its up neighbor B. The rule applies when the clicked cell is 0, causing it to flip and the up neighbor to flip based on the original values of the clicked cell and neighbor.

## P12-022

When the action is 'B' (glyph 'g1') and the clicked cell's value is 0, clicking it toggles its state to 1 while leaving all other cells unchanged. This rule applies specifically to the condition where the clicked cell is 0, as demonstrated by the transitions where 'B' flipped from 0 to 1 without affecting neighbors.

## P12-023

When the action is 'C' (glyph 'g3') and the clicked cell is 0, flip it to 1. All other cells remain unchanged. This rule applies specifically when the clicked cell's value is 0, as evidenced by the consistent transition from 0 to 1 in the third position across all observed cases, with no variation in other cells.

## P12-024

When the action is on a cell with glyph g2 and its value is 0, the next state flips the clicked cell. If the clicked cell is 1, it remains unchanged. The rule applies only to cells with glyph g2 and depends on the clicked cell's initial value.

## P12-025

Clicking E (glyph g2) flips its value to 1 if it was 0, and leaves other cells unchanged.

## P12-026

When the action is clicking a button with glyph 'g1' that is 0, the next state flips the clicked cell to 1 and the down neighbor (cell I) from 1 to 0, leaving other cells unchanged.

## P12-027

When the action is on a button with glyph 'g1' and the cell's value is 0, toggle the cell to 1 and leave all other cells unchanged.

## P12-028

When the action is G (glyph g3) and the clicked cell is 0, it flips to 1; otherwise, it remains unchanged. The rule applies only to the clicked cell, leaving all others unaffected.

## P12-029

When the action is H and the cell's value is 0, flip it to 1. Otherwise, no change.

## P12-030

Clicking button I (glyph g1) when its value is 0 flips it to 1, leaving all other cells unchanged. The rule applies only when the clicked cell is 0, ensuring the transition from 0 to 1 without affecting neighbors.
