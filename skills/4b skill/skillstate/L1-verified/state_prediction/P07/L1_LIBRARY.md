# L1 Skill Library

## P07-001

When a cell with glyph 'g2' is clicked and its value is 1, flip the cell and its right neighbor to 0.

## P07-002

Clicking a cell with glyph 'g2' flips it from 1 to 0 if it was 1. The rule applies to the clicked cell alone, with no neighbor effects, as all transitions show only the clicked cell changing.

## P07-003

Clicking a cell with glyph 'g3' toggles its value. If the cell's original value is 1, it becomes 0; if 0, it becomes 1. This rule applies to all instances of 'g3' regardless of neighboring cells, as the effect is determined solely by the clicked cell's original state.

## P07-004

When the action is performed on a cell with glyph 'g1', its value flips (0 becomes 1 and 1 becomes 0), regardless of the cell's original state. This applies to the 'C' button (third column, first row) and other 'g1' cells, with no further changes to neighboring cells.

## P07-005

Clicking a 'g3' glyph flips the clicked cell and sets its right neighbor to 0 only if the clicked cell was 1 before the action. This rule is validated by positive examples where D (g3) was 1 and E became 0, but contradicted by counterexamples where D was 0 and E remained unchanged. The condition depends on the clicked cell's original value, not its glyph alone. The rule is testable by checking if the glyph is 'g3' and the clicked cell's value before the action is 1. The update applies only when these conditions are met, ensuring consistency with observed outcomes and rejecting unsupported claims about universal applicability of the rule. The rule separates positive examples (where D was 1) from counterexamples (where D was 0) by the clicked cell's pre-action state. Other cases remain unverified.

## P07-006

Clicking button E (glyph g3) flips its value from 1 to 0 when it is 1 before the click, with no changes to neighboring cells. This is determined by the observed transitions where E's value changes from 1 to 0 in both cases, and no other cells are modified, indicating a self-acting rule for glyph g3 when the cell is 1.

## P07-007

When a button with glyph 'g2' is clicked, its state is flipped. The transition rule applies to all 'g2' buttons, flipping their own state from 0 to 1 or 1 to 0, with no changes to neighboring cells.

## P07-008

When the action is G (glyph g1) and the before state's G is 1, the next state flips G to 0 with no changes to other cells. This is confirmed by all transitions where G changes from 1 to 0 while other positions remain unchanged, consistent with a self-stencil effect.

## P07-009

When a cell with glyph 'g2' is clicked, flip the clicked cell. If the clicked cell was 1 before the click, flip its left neighbor. The left neighbor's state is determined solely by the clicked cell's original value, not the goal or other factors. All changes are applied simultaneously using the original board state. The rule applies independently of the goal and remaining clicks. The condition separates in_bucket examples (where the rule holds) from counterexamples (where it fails). The rule is validated by in_bucket examples and contradicted by counterexamples, with no uncertain cases remaining. The exact update is: flip the clicked cell, and if it was 1, flip its left neighbor. This aligns with observed behavior in both positive and negative cases.

## P07-010

Clicking button H (glyph 'g2') when it is 1 before the click flips it to 0. Its right neighbor (I) is updated to 0 if the (clicked, neighbor) pair is (1,0) or (1,1), based on the neighbor_table_00_01_10_11. The rule applies only when H is 1 before the click, and neighbor changes are determined by the neighbor_table regardless of the neighbor's original value. The skill's claim is partially supported by evidence but fails in cases where I was 1 before the click, as shown in counterexamples. The condition is validated for H=1 and I=0/1, with neighbor_table entries for (1,0) and (1,1) both resulting in I=0.

## P07-011

When the action is 'I' (glyph 'g1') and the clicked cell is 1, it is flipped to 0, with no changes to neighboring cells.

## P07-012

When a button with glyph 'g3' is clicked, flip the cell itself. If the cell to the left is 0, flip it as well. The rule applies regardless of prior states or neighboring cells.

## P07-013

When the action is on a cell with glyph 'g3', flip the cell and its left neighbor regardless of the cell's value. This rule applies to button 'B' (glyph 'g3'), flipping it and its left neighbor (A) in all cases, as evidenced by the counterexamples where the cell's value was 1 but the rule still triggered.

## P07-014

Clicking a button with glyph 'g2' and value 0 flips it to 1, with no changes to other cells.

## P07-015

When the action is on a cell with glyph 'g3', the cell is flipped (0→1 or 1→0), and only the left and right neighbors are updated based on their original values and the clicked value according to the neighbor_table_00_01_10_11 rule, regardless of the cell's pre-action value.

## P07-016

When the action is 'C' and the clicked cell is 0, flip it to 1 and toggle the down neighbor (D) if it is 0, leaving other cells unchanged.

## P07-017

When the action is 'E' (glyph 'g3') and the clicked cell is 1, the clicked cell is flipped to 0, and the left neighbor (D) is flipped from 0 to 1. This rule applies based on the original values of the clicked cell and its left neighbor, with the neighbor_table entry for (1,0) determining the neighbor's final value.

## P07-018

When the action is E (glyph g3) and the clicked cell's value is 0, flip the clicked cell (E) and its left neighbor (D) to 1, based on the neighbor_table entry for (0,1). The rule must use the original neighbor value (before the click) to determine the update, not the modified value. This resolves counterexamples where the neighbor's original state (e.g., D=1) conflicts with the (0,0) entry used in the original skill. The condition remains uncertain for cases where the neighbor's original value is 0, as the neighbor_table entry for (0,0) is not explicitly validated in the evidence.

## P07-019

Clicking 'D' (glyph 'g3') flips its value regardless of its current state. The next state is the original state with 'D' toggled (0→1 or 1→0), and no other cells changed. This rule aligns with all observed examples, including counterexamples where 'D' was 1 and flipped to 0. The initial skill's claim that flipping occurs only when 'D' is 0 was incorrect. The correct condition is that 'D' (glyph 'g3') always toggles on click, with no exceptions. The update is a binary flip of the clicked cell's value, preserving unaffected cells.

## P07-020

When the action is on a cell with glyph 'g3' and the cell's value is 0, flip it to 1. This applies to the clicked cell only, with no changes to neighbors.

## P07-021

Clicking button F (glyph g2) flips its value regardless of its state before the action. The rule applies universally, with no neighbor modifications due to the 'self' stencil. The flip operation transforms 0→1 and 1→0, consistent with the 'flip' effect. This rule aligns with all in_bucket examples and cross-feedback, confirming that flipping occurs irrespective of prior state. The 'self' stencil ensures no neighbor changes, and the update preserves unaffected values.

## P07-022

When the clicked cell is 0, it is flipped to 1, and its neighbors (E and H) remain unchanged based on the neighbor_table for (clicked=0, neighbor=0) and (clicked=0, neighbor=1).

## P07-023

When the action is H (glyph g2) and the clicked cell is 0, the clicked cell becomes 1, and the right neighbor (I) becomes 0. This rule applies specifically to glyph g2 and is triggered by the clicked cell's initial value of 0, flipping it and its right neighbor as described.

## P07-024

Clicking button H toggles its state (0→1 or 1→0) and applies neighbor_table rules to adjacent cell I, based on H's original value and I's original value. The neighbor_table consistently sets I to 0 in all cases (00→0, 01→0, 10→0, 11→0), meaning I remains unchanged regardless of H's state. This aligns with the counterexample where H=1 and I=0: I remains 0 after the update. The rule applies universally to H's state and I's update, with no exceptions. Other cells (e.g., G, F, E) remain unaffected. The original claim of 'no changes to other cells' is correct, as neighbor_table rules only govern I's update.

## P07-025

When the action is 'I' (glyph 'g1'), the clicked cell (button 'I') is flipped. The next state is the original state with the 9th bit (button 'I') toggled (0→1 or 1→0), not set to 1. This rule aligns with all observed examples, including counterexamples where the bit changes from 1→0 (flipping). The prior claim of '8th bit' and 'set to 1' was incorrect, as evidenced by the 5 counterexamples showing consistent flipping behavior.
