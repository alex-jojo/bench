# L1 Skill Library

## P12-001

When the clicked cell has glyph 'g2', flip the clicked cell and the cell above it.

## P12-002

Clicking a cell with glyph 'g2' flips its value (0→1, 1→0) regardless of its original state. Other cells remain unaffected. The rule applies to all 'g2' cells, ensuring consistent flipping behavior for both 0 and 1 states, with no exceptions or conditions based on prior values. This update is applied directly to the clicked cell, leaving neighboring cells unchanged as per the task's rules of simultaneous application and boundary clipping.

## P12-003

Clicking a cell with glyph g2 and value 1 toggles itself, its left, and up neighbors.

## P12-004

Clicking a g1 cell that is 1 flips it to 0 and sets its right and below neighbors to 1. If the clicked cell is 0, no changes occur. The rule applies only when the clicked cell's value is 1, and other cases are left open.

## P12-005

Clicking a g1 button that is 1 flips the clicked cell to 0 and toggles the right neighbor cell.

## P12-006

When the clicked cell is 'g1', flip the clicked cell and the cell directly below it. Otherwise, leave the state unchanged.

## P12-007

Clicking button C (glyph g3) flips its value, leaving all other cells unchanged. This rule applies when the clicked cell is either 0 or 1, as observed in both transitions where C changes from 1→0 and 0→1 while other cells remain unchanged. The rule is consistent with in_bucket examples and cross_feedback cases where C flips regardless of its initial state, though some counterexamples remain unexplained due to limited data.

## P12-008

When the clicked cell E has value 1 and its glyph is g2, the next state flips the clicked cell and its left neighbor D. This rule applies when the clicked cell is 1, toggling both the clicked cell and its left neighbor regardless of their original values, while keeping other cells unchanged.

## P12-009

When the action is E and the value of E is 1, flipping E changes it to 0, while all other cells remain unchanged. If E is 0, no change occurs.

## P12-010

When the action is to click a button with glyph g1, the next state is computed by flipping the clicked cell and the cell directly below it. If the cell below is out of bounds, it remains unchanged. The clicked cell's value is flipped, and the cell below is flipped if it exists.

## P12-011

Clicking button F toggles its value regardless of its previous state, and leaves all other cells unchanged. The rule applies universally to F, toggling its value and leaving others unaffected.

## P12-012

Clicking button G (glyph 'g3') when its value is 1 flips it to 0. If the clicked cell is 'g3' and its value is 1, the next state is the same as the current state except the clicked cell is set to 0. Other cases are left open.

## P12-013

When the action is clicking button H (glyph g3) and the cell's value before the click is 1, the next state of H becomes 0. All other cells remain unchanged.

## P12-014

Clicking button I (glyph g1) flips its value regardless of its previous state. All other cells remain unchanged.

## P12-015

When the action is to click a button with glyph 'g2', the effect is to flip the clicked cell and the cell directly above it. This rule applies when the clicked cell is 'g2', and the cells to be flipped are the clicked cell and its top neighbor, with all other cells remaining unchanged.

## P12-016

When the action is 'A', flip the clicked cell (A) regardless of its previous state. All other cells remain unchanged. This rule applies specifically to button A with glyph 'g2'.

## P12-017

When the clicked cell is 0, clicking it flips itself and its right neighbor. When the clicked cell is 1, clicking it flips its down neighbor. The rule applies only to buttons with glyph g1. If the clicked cell is 0 and its right neighbor is 1, it flips the right neighbor; if the right neighbor is 0, it leaves it unchanged. If the clicked cell is 1, its down neighbor flips regardless of its value. Other glyphs follow different rules not specified here.

## P12-018

When clicking button B (glyph g1) and its value is 0, flip B to 1 and set C to 0. Other cells may change unpredictably, violating the 'no other modifications' claim in prior rules. This rule applies only when B is 0, with no guarantees about other cells' behavior. All other cells remain unchanged unless explicitly modified by the rule's effect or external factors. The rule's validity is uncertain due to conflicting evidence in cross-feedback examples where E and other cells changed unexpectedly.

## P12-019

Clicking button B (glyph g1) when its value is 0 and the cell E (index 4) is 1 flips B and E. Other conditions are left open.

## P12-020

Clicking button E when it is 0 causes itself, its left neighbor (B), and its up neighbor (D) to flip. Other cells remain unchanged.

## P12-021

Clicking button E (glyph g2) when its value is 0 flips E and its up neighbor B. The rule applies when the clicked cell is 0, causing it to flip and the up neighbor to flip based on the original values of the clicked cell and neighbor.

## P12-022

When the action is 'B' (glyph 'g1') and the clicked cell's value is 0, clicking it toggles its state to 1 while leaving all other cells unchanged. This rule applies specifically to the condition where the clicked cell is 0, as demonstrated by the transitions where 'B' flipped from 0 to 1 without affecting neighbors.

## P12-023

When the action is 'C' (glyph 'g3') and the clicked cell is 0, flip it to 1. All other cells remain unchanged. This rule applies specifically when the clicked cell's value is 0, as evidenced by the consistent transition from 0 to 1 in the third position across all observed cases, with no variation in other cells. The cross_feedback examples are not genuine counterexamples because they involve clicked cells with value 1, which fall outside the rule's condition. The rule's condition (clicked cell is 0) is strictly required for the flip, and the observed 1→0 transitions in cross_feedback do not invalidate the rule, as they are not covered by its scope.

## P12-024

When the action is on a cell with glyph g2, the next state flips the clicked cell regardless of its value. The rule applies only to cells with glyph g2 and does not depend on the clicked cell's initial value.

## P12-025

Clicking E (glyph g2) flips its value to 1 if it was 0, and leaves other cells unchanged.

## P12-026

When the action is clicking a button with glyph 'g1', the next state flips the clicked cell and sets the down neighbor (cell I) to the original value of the clicked cell. This rule applies regardless of the clicked cell's value. The effect is determined by the neighbor_table_00_01_10_11 entries for the clicked cell and its down neighbor, where the final value of the down neighbor is the original value of the clicked cell. The rule does not require the clicked cell to be 0 or 1, and the down neighbor's value is directly set based on the clicked cell's original value before the click.

## P12-027

When the action is on a button with glyph 'g1' and the cell's value is 0, toggle the cell to 1 and leave all other cells unchanged.

## P12-028

When the action is G (glyph g3), the clicked cell flips (0→1, 1→0); all other cells remain unchanged. This rule applies universally to G regardless of its initial state, as evidenced by consistent flipping in both positive examples and counterexamples. The rule separates cases where G is clicked from others, ensuring only the clicked cell changes while preserving unaffected values.

## P12-029

When the action is H, flip the cell's value. Otherwise, no change.

## P12-030

Clicking button I (glyph g1) flips its value, leaving all other cells unchanged. The rule applies regardless of the clicked cell's state, ensuring a direct toggle between 0 and 1 without affecting neighbors.
