# L1 Skill Library

## P08-001

Clicking button A (glyph g3) flips A and B only if B is 1 before the action. This is supported by in_bucket examples where B=1 flips to 0, and cross_feedback cases where B=0 remains unchanged. The condition is that B must be 1 before the click. The update is: A is flipped (0→1, 1→0), and B is flipped if it was 1; otherwise, only A is flipped. This resolves contradictions in cross_feedback by treating B’s state as a conditional trigger.

## P08-002

Clicking button A (glyph g3) flips the cell and sets the cell to the right (B) and below (D) to 0, regardless of the cell's original value. The clicked cell toggles between 0 and 1, and its right and down neighbors are set to 0. This applies irrespective of the cell's initial state (0 or 1). The rule is consistent with all observed examples, including counterexamples where the original skill failed. The condition is based on the glyph (g3) and the cell's position (A), with no dependency on the cell's value before the click. The update is deterministic: flip the clicked cell and zero out its right and down neighbors. The rule is validated by the in_bucket and cross_feedback data, resolving contradictions in the original skill.

## P08-003

When a cell with glyph 'g1' is clicked and its value is 1, the cell becomes 0 and the cell directly below is flipped from 0 to 1.

## P08-004

When the action is on a cell with glyph 'g1' and the cell's value before the click is 1, the cell is flipped to 0, with no changes to neighboring cells.

## P08-005

Clicking button C (glyph g2) toggles its state (0→1 or 1→0) regardless of its previous value, as evidenced by both the in_bucket examples (where C flips from 1→0) and the cross_feedback counterexamples (where C flips from 0→1). The original rule incorrectly restricted the flip to only 1→0, but the counterexamples demonstrate that the action consistently toggles the cell. The rule applies independently of the goal, and the update is a binary flip for glyph g2 on cell C.

## P08-006

When the action 'D' (glyph 'g2') is clicked, if the cell's value is 1, it flips to 0. This rule applies to all instances where the cell is 1, as observed in the transitions. The effect is a direct flip of the clicked cell's value, regardless of neighboring cells, based on its original state.

## P08-007

When the action is 'E' (glyph 'g1') and the clicked cell's value is 1, the cell flips from 1 to 0. If the neighbor directly below (H) was 0 before the action, it flips to 1. If H was 1 before the action, it remains unchanged. This rule depends on the original value of H, as determined by the neighbor_table for (clicked=1, neighbor=0) and (clicked=1, neighbor=1).

## P08-008

When the action is E (glyph g1) and the clicked cell is 1, it becomes 0. No neighbors are affected.

## P08-009

Clicking button F (glyph g3) flips it regardless of its current value, with no changes to neighboring cells. The rule applies when the clicked cell is flipped, and neighbors remain unchanged regardless of their original state.

## P08-010

When the action is 'G' (glyph 'g2') and the clicked cell is 1, the clicked cell is flipped to 0, and the right neighbor (H) is flipped to 0 if it was 1. This rule applies based on the original values of the clicked cell and its right neighbor before the action.

## P08-011

When the action is H and the value of H is 1, the button H and its right neighbor I are both set to 0 in the next state.

## P08-012

Clicking button H (glyph g3) flips its value (0→1 or 1→0) and sets its neighbor I to 0 regardless of I's original state. The rule applies universally for (1,0) and (1,1) pairs, overriding the original claim that neighbors remain unchanged. This aligns with in_bucket examples (I remains 0 when H is 1) and cross_feedback counterexamples (I changes to 0 when H is 1). The neighbor_table_00_01_10_11 for (1,0) and (1,1) is 0, ensuring consistency with observed behavior.

## P08-013

Clicking a cell with glyph 'g1' flips its value regardless of current state. When the action is 'I' (button I), the glyph is 'g1', so the cell's value is flipped (0→1 or 1→0), with no changes to neighbors. The skill's original rule is incorrect as counterexamples show flipping 0→1, not 1→0. The correct condition is that 'g1' cells always flip, not dependent on initial value. The update is a binary flip of the clicked cell, with neighbors unchanged. The rule applies universally, not conditionally on prior state.

## P08-014

When clicking a button with glyph 'g3' and the clicked cell's value is 0, flip the clicked cell and its right neighbor (B).

## P08-015

When the action is performed on a cell with glyph 'g3' and the cell's value is 0, it flips to 1. The next state is the original state with the first bit (index 0) changed from 0 to 1, leaving all other cells unchanged.

## P08-016

When the action is 'B' (glyph 'g1'), the clicked cell (B) is flipped. The down neighbor (E) is set to 1 regardless of its original value, overriding any neighbor_table logic. This rule aligns with in_bucket examples where E becomes 1 when B is 0 or 1, and contradicts the original rule that (0,1) → 0. The cross_feedback counterexamples validate this update, as E remains 1 when B=0 and E=1, consistent with the rule.

## P08-017

Clicking button B (glyph g1) flips its value from 0 to 1 when the cell is 0, with no other changes to the board. This is confirmed by the transitions where B's value changes from 0→1 in all cases, while other cells remain unchanged, consistent with the rule that only the clicked cell is flipped.

## P08-018

The action toggles the clicked cell's value (0→1 or 1→0) and leaves neighboring cells unchanged. The effect is a direct flip of the clicked cell's state, with no changes to neighbors.

## P08-019

When the action is D (glyph g2), toggle the clicked cell regardless of its value. The next state is the same as the before state except for the clicked cell, which is flipped (0→1 or 1→0). The rule applies irrespective of the clicked cell's original value.

## P08-020

When the action is E (glyph g1) and the clicked cell is 0, flip the clicked cell and its down neighbor (H).

## P08-021

When the action is on a cell with glyph 'g1', flip it. Otherwise, no change.

## P08-022

When the action is on a cell with glyph 'g3', flip the cell's value (0→1 or 1→0) regardless of its original state. This rule accounts for both 0→1 and 1→0 transitions, as evidenced by the counterexample where 'g3' toggles 1→0. The condition is triggered by 'g3' glyph, and the update is a value inversion.

## P08-023

Clicking button G (glyph 'g2') flips its value regardless of its current state. This rule is derived from the in_bucket examples where G transitions from 0→1 and counterexamples where G transitions from 1→0, indicating a universal flip regardless of initial value. The rule applies only to cell G, with no effect on neighbors as per observed state changes. The condition is that the cell's value is flipped (0→1 or 1→0) when clicked, irrespective of its original state. This conclusion is supported by both positive examples (in_bucket) and counterexamples (cross_feedback), as the skill's original claim was incomplete and contradicted by the feedback. The exact update is: flip G's value (0→1 or 1→0) based on the click, with unaffected neighbors remaining unchanged.

## P08-024

When the action is a button with glyph 'g3' and the clicked cell is 0, the next state flips the clicked cell to 1 and sets its right neighbor (I) to 0, based on the original board values before the click.

## P08-025

When the action is on button H (glyph 'g3'), it flips (0→1 or 1→0) regardless of its current value, and no other cells are affected. This rule is validated by consistent transitions in in_bucket examples and confirmed by cross_feedback where H flips correctly and other cells remain unchanged, despite some counterexamples that incorrectly assume exclusivity. The rule applies independently of the goal and remaining clicks, aligning with the public task guide's instructions.

## P08-026

Clicking button 'I' (glyph 'g1') flips its value. If the clicked cell is 0, it becomes 1; if 1, it becomes 0. This rule applies regardless of neighboring cells, as transitions show only the clicked cell changes in all cases.
