# L1 Skill Library

## P06-001

Clicking button A (glyph 'g2') flips its value regardless of its original state. The transition rule for 'g2' applies universally, changing 0→1 and 1→0. This is confirmed by in_bucket examples where A=1→0 and A=0→1, and cross_feedback cases where A=0→1 (contradicting the initial claim of '1→0 only'). The rule is consistent across all observed cases, including counterexamples where the clicked cell was 0 but flipped to 1. The skill's original description was incomplete, as the rule applies irrespective of the clicked cell's initial value.

## P06-002

When clicking a cell with glyph 'g2', flip the cell and its left neighbor regardless of the cell's value. The condition is solely based on the glyph, not the cell's value. This rule explains both the in_bucket examples and the cross_feedback counterexamples, as the counterexamples show the flip occurs even when the cell's value is 0, violating the original skill's value-dependent condition. The revised rule aligns with the observed behavior in all cases, including the counterexamples, by removing the value dependency. The update is consistent with the provided evidence, as the skill now applies universally to 'g2' glyphs, regardless of their initial state.

## P06-003

When the action is 'C' (glyph 'g2'), flip the clicked cell (C) and its left neighbor (B) regardless of the clicked cell's value before the click. The rule applies universally for this glyph, overriding the original condition of requiring the clicked cell to be 0. This conclusion is supported by in_bucket examples where the rule succeeded and cross_feedback counterexamples where the rule was applied even when the clicked cell was 1, indicating the condition is not dependent on the clicked cell's state. The update ensures C and B are flipped in all cases, aligning with observed outcomes despite contradictions in the original hypothesis.

## P06-004

Clicking a 'g3' glyph button with a value of 1 flips it to 0, with no changes to neighboring cells. This rule applies to all 'g3' buttons, as their transitions depend solely on the clicked cell's original value.

## P06-005

When the action is 'D' (glyph 'g3') and the cell is 1, it flips to 0. This is confirmed by the observed transitions where clicking 'D' changes its value from 1 to 0 in all cases, consistent with a flip rule applied to the cell's original state.

## P06-006

When the action is on a g1 cell with value 1, flip the cell and neighbors based on their original values: neighbors with value 0 become 1, and neighbors with value 1 remain 1. The cell itself flips from 1 to 0. This rule separates positive examples (in_bucket) from counterexamples (cross_feedback) by ensuring neighbors with original value 1 are unchanged, aligning with observed failures in the feedback. The cell flip and neighbor updates are applied independently of the goal, using original values before the action.

## P06-007

Clicking a cell with glyph 'g2' and value 0 flips it to 1, and each neighbor is flipped based on the neighbor_table_00_01_10_11. If the neighbor's original value is 1, it becomes 0; if 0, it becomes 1.

## P06-008

When the action is on a cell with glyph 'g1' and the cell's value is 1, the cell becomes 0. Its right and down neighbors are flipped (0 becomes 1, 1 becomes 0). Other cells remain unchanged.

## P06-009

When clicking a cell with glyph 'g1' that is 1 before the click, flip the cell to 0. For its right and down neighbors, set them to 1 if they were 0 in the original state, otherwise leave them unchanged based on their original values. The rule applies only when the clicked cell is 'g1' and is 1 before the click. Neighbors are updated using their original values, not the next state. This separates in_bucket examples (e.g., E=1, F=1, G=0 → F remains 1, G becomes 1) from counterexamples where neighbors are incorrectly modified (e.g., F=1 → 0, violating 'leave unchanged' for 1s). The condition is defined by the cell's glyph and value before the click, with neighbor updates dependent on their original states.

## P06-010

When the action is H, the next state flips H to 1 if it was 0, or to 0 if it was 1 (regardless of original value), flips the up (E) and left (G) neighbors based on their original values, and leaves other cells unchanged. The condition strictly requires the action to be H, not the clicked cell's value. Counterexamples show the rule applies universally for action H, with no dependency on the clicked cell's initial state. The update preserves unaffected values and adheres to the public task guide.

## P06-011

Clicking button F with glyph g3 flips it regardless of its original state. This rule applies universally, as evidenced by both the in_bucket examples (where F=1→0) and the cross_feedback counterexamples (where F=0→1), indicating the flip occurs irrespective of the cell's initial value. The rule is consistent across all observed cases, with no exceptions identified. The update is a direct flip of the clicked cell, with no dependencies on neighboring cells or other conditions.

## P06-012

Clicking a cell with glyph 'g1' flips the cell and its right neighbor. This rule applies when the clicked cell's glyph is 'g1', and the effect is determined by the neighbor_table entry for (clicked, neighbor) = (1,1), resulting in both the clicked cell and its right neighbor being set to 0.

## P06-013

When clicking a cell with glyph 'g1' and the cell's value is 1, the cell is flipped (0→1 or 1→0) and its right neighbor is flipped based on the original values. For (clicked=1, neighbor=0), the neighbor becomes 1; for (clicked=1, neighbor=1), the neighbor becomes 0.

## P06-014

When the action is 'I' (glyph 'g1') and the clicked cell is 1, it flips to 0 without affecting neighbors. This is confirmed by transitions where the clicked cell changes from 1 to 0 in all cases, with no changes to adjacent cells, aligning with the 'self' stencil rule for 'g1'.

## P06-015

Clicking a cell with glyph 'g2' flips its value. If the cell is 0, it becomes 1; if 1, it becomes 0. This applies when the cell's value is 0, as observed in transitions where the clicked cell (A) changes from 0 to 1 in all cases, regardless of neighboring states.

## P06-016

When a button with glyph 'g2' is clicked, the clicked cell and its left neighbor are flipped. This rule applies to all instances where the action is performed on a 'g2' glyph button, regardless of the initial state.

## P06-017

When the action is 'C' (glyph 'g2') and the clicked cell's value is 0, the next state flips the values of B and C. This is determined by observing that clicking 'C' (0) consistently toggles B and C in all transitions where the clicked cell is 0, regardless of other cell states. The rule applies only when the clicked cell is 0, and the counterexamples in cross_feedback are either irrelevant (clicked cell is 1) or misinterpreted (e.g., B flips to 0 from 1, which aligns with flipping, not setting to 1). The skill's original claim of 'setting to 1' was incorrect; the correct effect is flipping.

## P06-018

When the action is B (glyph 'g3'), the cell's value is flipped (0→1 or 1→0) without affecting neighbors. The rule applies to all cells with glyph 'g3', regardless of their initial state. Counterexamples show that the cell is flipped even when it is 1, contradicting the original hypothesis that flipping only occurs for 0→1. The correct condition is that the cell's value is inverted on each click, not restricted to 0→1. The original skill's claim was incomplete, as evidenced by the cross_feedback examples where B=1 was flipped to 0. The rule must universally flip the cell's value for 'g3' glyphs, independent of its initial state.

## P06-019

Clicking button D toggles its value (0→1 or 1→0) regardless of its initial state. The rule applies independently of neighboring cells, as the effect is a direct flip of the clicked cell's state.

## P06-020

When clicking a cell with glyph 'g1', it flips (0→1, 1→0), and its right and down neighbors (if they are 1) become 0. This applies based on the original state before the click, with neighbors updated independently according to their original values.

## P06-021

When the action is on a cell with glyph 'g2' and the clicked cell's value is 1, the cell flips to 0. Its up (row-1) and left (column-1) neighbors are flipped: if the neighbor was 0, it becomes 1; if the neighbor was 1, it becomes 0. This applies only when the clicked cell is 1, and neighbors are processed based on their original values before the click.

## P06-022

When clicking a 'g2' glyph button with a value of 0 before the click, the clicked cell flips to 1, and its up and left neighbors are flipped (0→1 and 1→0) based on their original values.

## P06-023

When the action is clicking a cell with glyph 'g1', the cell is flipped, and its right and down neighbors are flipped regardless of their original value. The condition is solely based on the glyph, not the cell's value. This rule applies universally to 'g1' cells, as evidenced by in_bucket examples where the rule correctly triggered flips. Cross_feedback examples were misanalyzed due to incorrect neighbor identification (down neighbor of E is H, not G). The exact update is: flip the clicked cell and its right and down neighbors, preserving unaffected values. The rule is consistent with in_bucket examples and resolves cross_feedback contradictions by correcting neighbor relationships. The skill is validated by the in_bucket counts (consistent: 1, contradicted: 2) and cross_feedback resolution through accurate neighbor mapping.

## P06-024

When the action is on a 'g2' glyph button with a value of 1, the clicked cell becomes 0, and all adjacent neighbors are flipped (0 becomes 1 and 1 becomes 0).

## P06-025

When the clicked cell has glyph 'g2' and its value is 0, the clicked cell is flipped to 1, and all its neighbors that are 0 are flipped to 1.

## P06-026

Clicking button F (glyph g3) flips its value. The action toggles the state of the clicked cell if its glyph is g3, regardless of its original value.

## P06-027

When the glyph is 'g1' and the clicked cell is 0, the clicked cell becomes 1 and the right neighbor is flipped (0→1, 1→0). The rule applies only when the clicked cell is 0 and the glyph is 'g1', using the original board state for simultaneous updates. This condition aligns with the in_bucket example and resolves cross_feedback contradictions by rejecting invalid cases where the clicked cell is 1.

## P06-028

Clicking a 'g1' glyph cell (e.g., G) flips the cell and its right neighbor (H) to the opposite value (0→1 or 1→0). This rule applies when the glyph is 'g1', regardless of the cell's pre-click value. The effect is determined by the glyph and the clicked cell's value, not the goal or other clicks.

## P06-029

Clicking button 'I' flips its value from 0 to 1 when it is 0, and from 1 to 0 when it is 1, based on the observed state transitions where the 8th index (cell 'I') is the only changed position in all examples.
