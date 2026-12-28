# L1 Skill Library

## P01-001

When clicking a cell with glyph 'g3' that is in state 1, the clicked cell and its left neighbor are flipped to 0, while other neighbors remain unchanged. This rule applies specifically to glyph 'g3' cells in state 1, triggering a state transition where the clicked cell and left neighbor are set to 0 based on the neighbor_table for (clicked=1, neighbor=1) and (clicked=1, neighbor=0).

## P01-002

Clicking a cell with glyph 'g1' flips its value (0→1, 1→0) and leaves neighboring cells unchanged, regardless of the cell's initial state. The rule applies universally to 'g1' glyphs, independent of their original value. Counterexamples in feedback indicate the original rule (restricting flips to value 1) was incorrect, as 'g1' cells with value 0 also flip. The correct condition is: if the clicked cell has glyph 'g1', its value toggles, and neighbors remain unaltered. This update matches all consistent examples and resolves contradictions by applying the flip universally to 'g1' glyphs.

## P01-003

When the action is 'C' (glyph g3), the second and third cells in the first row (positions 1 and 2) are flipped to their opposite values. This rule is derived from transitions where clicking 'C' consistently toggles these specific cells regardless of their initial state, as observed in all provided examples.

## P01-004

When the action is 'D' (glyph 'g3'), the clicked cell is flipped (0→1, 1→0) regardless of its original value. The stencil is 'self', affecting only the clicked cell. This rule applies universally, as the counterexample demonstrates that a 0 cell flips to 1, contradicting the original hypothesis that flipping only occurs when the cell is 1.

## P01-005

When the action is 'E' (glyph 'g2') and the clicked cell is 1, flip the cell and its left and right neighbors. This rule applies to all instances where the clicked cell is g2 and its value is 1, resulting in the cell and adjacent left/right cells being toggled from 1 to 0.

## P01-006

When the clicked cell has glyph 'g2', flip the clicked cell and apply the neighbor_table to the right neighbor based on the clicked cell's original state and the neighbor's original state. The neighbor_table is: (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 0. The clicked cell is always flipped regardless of its original state. The right neighbor is updated according to the neighbor_table entries for (clicked, neighbor) pairs. The clicked cell's state is flipped, and the right neighbor's state is determined by the neighbor_table based on the original values of the clicked and neighbor cells before the action. Other cells remain unchanged. The rule applies independently of the goal and remaining clicks. The action is applied simultaneously using the original board state, with no chained clicks or boundary clipping.

## P01-007

When the action is 'F' (glyph g2) and the clicked cell (F) is 1 before the click, the cell flips to 0. The next state is identical to the before state except for the fifth position (F), which changes from 1 to 0. This rule applies specifically to glyph g2 and the value of the clicked cell before the action.

## P01-008

Clicking a button with glyph 'g2' when it is 1 sets the button to 0 and flips its right neighbor (0 becomes 1, 1 becomes 0). This rule aligns with in_bucket examples and cross_feedback counterexamples, as flipping the right neighbor resolves contradictions in the original hypothesis. The condition is that the clicked cell must be 1, and the right neighbor's state is updated based on the neighbor_table_00_01_10_11 for (clicked, neighbor) pairs. The rule is validated for all observed cases, including when the neighbor was 0 or 1, with no unresolved uncertainty.

## P01-009

When clicking a cell with glyph g2 and the cell's value is 1, flip the cell and its right neighbor.

## P01-010

When the action is H (glyph g1), the clicked cell is flipped (0→1 or 1→0). Neighbors are not updated, and unaffected values remain unchanged. The rule applies regardless of the clicked cell's original value or neighbor states.

## P01-011

Clicking button I (glyph g1) toggles its value (0→1 or 1→0) universally, as confirmed by consistent in_bucket cases and cross_feedback examples. The original claim of '1→0 flip' is invalid because cross_feedback shows 0→1 flips also occur. The condition is that the glyph 'g1' on button I always triggers a flip, regardless of its pre-action state. The update is a direct toggle, with no exceptions. Other cases remain unobserved and open.

## P01-012

When the action is on button B (glyph g3), flip the left neighbor (A) and the clicked cell (B) based on their original values. If A was 0 and B was 0, both become 1; if A was 0 and B was 1, A becomes 1 and B becomes 0; if A was 1 and B was 0, A becomes 0 and B becomes 1; if A was 1 and B was 1, both become 0.

## P01-013

Clicking a 'g1' button with value 0 flips it to 1, with no changes to neighbors.

## P01-014

When clicking a button with glyph 'g3' and the clicked cell's value is 1, flip the clicked cell and its left neighbor.

## P01-015

Clicking a button with glyph 'g3' flips its value (0→1 or 1→0) regardless of its current state. The action affects only the clicked cell, changing its state independently of neighboring tiles. The rule applies universally, not limited to 0→1 flips.

## P01-016

When the action is on button C (glyph g3) and the cell's value is 0, it flips to 1. No neighbors are affected.

## P01-017

When the action is 'D' (glyph 'g3'), flip the value of the clicked cell (D). This rule applies regardless of the cell's prior state, as all observed transitions show D's value toggling between 0 and 1 upon interaction.

## P01-018

Clicking 'E' (glyph g2) flips it from 0 to 1 if it was 0, with no changes to neighbors. This is confirmed by transitions where the fifth character (E) consistently changes from 0 to 1 in all before states, while other cells remain unchanged, indicating a direct flip rule for g2 when the cell is 0.

## P01-019

Clicking button F toggles its value regardless of the before state, with no changes to other cells. The toggle applies to the clicked cell alone, independent of its original value or neighboring cells.

## P01-020

When the action is 'G' and the clicked cell's value is 0, it flips to 1. The rule applies only to the clicked cell (G), with no changes to neighboring cells, based on the cell's original state before the action.

## P01-021

Clicking button H (glyph g1) flips its value (0→1 or 1→0) regardless of its current state, with no effect on neighboring cells. This is determined by the observed transitions where H's state always toggles on click, contradicting the initial claim that flipping occurs only when H is 0. The cross-feedback counterexamples (e.g., H=1→0) confirm that flipping occurs irrespective of H's initial value, while in_bucket examples (H=0→1) align with this rule. The condition is that the clicked cell's value is inverted, and neighbors remain unchanged, consistent across all tested cases.

## P01-022

Clicking button 'I' flips it from 0 to 1 or 1 to 0, with no effect on neighboring cells. The update depends solely on the clicked cell's original value, not its glyph or neighbors' states. Neighbors remain unchanged regardless of the clicked cell's value or neighbors' values. The rule applies universally to 'I' regardless of its initial state or neighbors' states, as evidenced by consistent flips in all cases and counterexamples aligning with the flip behavior.
