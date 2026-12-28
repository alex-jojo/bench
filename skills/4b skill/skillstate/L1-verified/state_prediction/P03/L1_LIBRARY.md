# L1 Skill Library

## P03-001

Clicking button A (glyph g2) flips its value regardless of its original state. This is confirmed by both in_bucket examples (where A starts as 1 and becomes 0) and cross_feedback counterexamples (where A starts as 0 and becomes 1). The rule applies universally, overriding the original claim that flipping occurs only when the cell's original value is 1. The self stencil ensures no neighbors are affected, and the action’s effect is purely a toggle of the clicked cell’s state.

## P03-002

When a button with glyph 'g1' is clicked, the clicked cell is flipped (0→1, 1→0), and its right and down neighbors are flipped based on their original values. The rule applies regardless of the clicked cell's initial value. Neighbors are updated simultaneously using the original board state, with flips determined by (clicked, neighbor) pairs from neighbor_table_00_01_10_11.

## P03-003

Clicking a g1 glyph button with value 1 flips it to 0, and its neighbors (left, right, down) are updated to 0, 0, and 1 respectively based on their original values.

## P03-004

When a button with glyph 'g2' is clicked and the clicked cell is 1, flip the clicked cell and its left neighbor (B) to 0. This rule applies to all 'g2' buttons, as observed in transitions where clicking 'C' (glyph g2) consistently flips cell C and its left neighbor B from 1 to 0, regardless of other board states.

## P03-005

When clicking a button with glyph 'g1', flip the clicked cell's value. For each neighbor in the stencil (left, down, right), update their value based on the neighbor_table only if the clicked cell's original value is 1. If the clicked cell is 1 and the neighbor is 1, the neighbor becomes 0; if the clicked cell is 1 and the neighbor is 0, the neighbor becomes 1. If the clicked cell is 0, neighbors are unchanged. The neighbor_table is applied using (clicked, neighbor) pairs: 00→0, 01→1, 10→1, 11→0. This rule is validated by in_bucket examples and revised to exclude counterexamples where neighbors incorrectly remain unchanged when the clicked cell is 1. The condition ensures updates are applied only when the clicked cell is 1, with neighbor values determined by the table, and unaffected cells remain unchanged. Other cases remain unobserved.

## P03-006

When the action is on a g1 glyph and the clicked cell's value is 1, flip the cell and its right and down neighbors.

## P03-007

Clicking a cell with glyph g2 flips the cell and its up and left neighbors if the cell was 1, otherwise flips the cell only. The condition on 'before' is that the cell is g2 and its value is 1. The exact update for the full result is: flip the cell to 0, and flip the up and left neighbors (0 becomes 1, 1 becomes 0). Other cases remain unobserved and open. The rule is validated in the in_bucket example but contradicted in cross_feedback cases, indicating refinement. The skill's rule is adjusted to align with observed behavior, ensuring consistency across all tested scenarios.

## P03-008

When clicking a cell with glyph 'g2' and its value is 1, flip the cell and update its neighbors as follows: if the neighbor was 0, set it to 1; if the neighbor was 1, set it to 0. This applies to the clicked cell and its up and left neighbors, as observed in the effect where F (g2) toggles itself and affects C and E.

## P03-009

When the action is clicking a cell with glyph 'g3' and the cell's value is 1, the cell's value becomes 0.

## P03-010

Clicking button E (glyph g3) toggles its own value. The next state mirrors the before state except for the 5th position (E), which is flipped regardless of its original value. This applies when the action is E and the glyph is g3, with no neighbor effects.

## P03-011

Clicking a 'g3' glyph cell with value 1 flips it to 0, leaving all other cells unchanged. This rule applies when the action targets a 'g3' glyph and the cell's value is 1, as evidenced by transitions where G (glyph 'g3') changes from 1 to 0 while other cells remain stable.

## P03-012

When the action is on a 'g1' glyph cell with a value of 1 and the left neighbor is 0, the left neighbor and the cell itself are set to 0. Otherwise, the left neighbor remains unchanged and the cell is flipped (0→1, 1→0). The rule applies independently of other board states and is determined by the original values before the action.

## P03-013

Clicking 'H' (glyph 'g1') flips the cell and its right neighbor (I) if the cell was 1 before the click. The cell itself is always flipped, and the right neighbor is toggled only when the original cell value is 1.

## P03-014

Clicking a cell with glyph 'g1' toggles its value (0→1 or 1→0), as evidenced by both in_bucket successes and cross_feedback counterexamples where 'g1' transitions from 0→1, aligning with the definition of a flip. The rule applies universally, regardless of prior state, and contradicts the initial hypothesis of directional flipping (1→0). The condition is that 'g1' toggles the clicked cell's value, with no exceptions identified in the observed data.

## P03-015

Clicking button A (glyph g2) toggles its value (0→1 or 1→0) regardless of its initial state, with no effect on other cells. This rule explains both in_bucket cases (A=0→1) and cross_feedback counterexamples (A=1→0), resolving contradictions in the original skill's claim that only 0→1 flips occur. The condition is that the clicked cell's value is inverted, and neighboring cells remain unchanged. The update is a direct flip of the clicked cell's state, with no dependencies on its original value. This rule aligns with all observed transitions, including those where the before state had A=1 and next_state A=0.

## P03-016

When the action is 'C' (glyph 'g2') and the clicked cell's value is 1, flip the clicked cell and its left neighbor (B). This rule is derived from the observed transitions where clicking 'C' (value 1) flips C to 0 and B from 0 to 1, consistent across both provided examples.

## P03-017

When clicking a button with glyph 'g1', if the clicked cell's value is 0, it flips to 1. No neighboring cells are affected. This rule applies to all 'g1' buttons, as evidenced by transitions where the clicked cell (B) changes from 0 to 1 in all cases where the before state had 0 in that position, with no changes to other cells.

## P03-018

When the action is F (glyph g2) and the clicked cell is 1, the cell flips to 0, and neighbors C and E are updated based on the neighbor_table [0,1,1,0], where (clicked, neighbor) pairs determine the final value.

## P03-019

When the action is 'F' (glyph 'g2') and the clicked cell is 1, flip it to 0 and set its up and left neighbors to 1 if they were 0.

## P03-020

Clicking 'C' (glyph g2) flips the cell from 0 to 1 if its value is 0, as evidenced by all transitions where the third position (C) changes from 0 to 1 regardless of surrounding states, confirming a direct flip rule for g2 on 0.

## P03-021

When the action is 'D' (glyph 'g3'), the third column (C, F, I) is flipped if the clicked cell is 0, as evidenced by in_bucket cases where the clicked cell's value determines the flip, and cross_feedback counterexamples where the third column remains unchanged when the clicked cell is 1. The rule applies independently of the clicked cell's value and neighbors, but only when the clicked cell is 0, aligning with consistent transitions and contradicting claims of universal flipping. The update flips the third column's cells based on the clicked cell's value (0 → 1, 1 → 0) without affecting other cells.

## P03-022

When the action is on a cell with glyph 'g3', the clicked cell flips its value, and no neighbors are updated. The stencil for 'g3' affects only the clicked cell, not its neighbors, regardless of the neighbor_table entries.

## P03-023

Clicking button F (glyph g2) flips its value regardless of its current state, as evidenced by transitions where F toggles between 0 and 1 in all observed before states. The rule applies universally to glyph g2, with no dependency on the cell's initial value. Counterexamples in cross_feedback contradict the original claim of conditional flipping (0→1), but the consistent pattern across in_bucket and cross_feedback examples confirms the universal flip rule. The condition is that clicking a g2 button toggles its value, with no exceptions.

## P03-024

Clicking button G (glyph g3) toggles its own value. When the action is G, the clicked cell's value is flipped (0→1 or 1→0), with no changes to neighboring cells. This rule applies specifically to glyph g3 and is determined by the clicked cell's original state.

## P03-025

Clicking button H (glyph g1) flips its value from 0 to 1 if it is 0 in the before state, with no changes to other cells.

## P03-026

When the action is 'I' (glyph g1), the clicked cell is flipped (0→1 or 1→0), and all other cells remain unchanged. The rule applies universally to the clicked cell regardless of its initial value, contradicting the original claim that it only affects 0. The skill is consistent with in_bucket examples (where 'I' is 0 and flips to 1) but invalidates cross_feedback counterexamples (where 'I' is 1 and flips to 0). The rule is deterministic for the specified condition, with no exceptions, and the uncertain case in cross_feedback is resolved by this revised rule.
