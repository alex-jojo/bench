# L1 Skill Library

## P10-001

Clicking 'A' (glyph 'g3') flips it from 1 to 0 if it was 1 before, with no neighbor changes. This is confirmed by transitions where 'A' consistently changes from 1 to 0 while others remain unchanged, aligning with the rule that glyph 'g3' cells flip on 1-clicks without affecting neighbors.

## P10-002

When the action is on a 'g3' glyph cell and the clicked cell is 1, the clicked cell is flipped to 0, and its left neighbor is also flipped to 0.

## P10-003

When the action is 'B' (glyph 'g1'), the clicked cell toggles its value (0 becomes 1, 1 becomes 0). This rule applies regardless of the cell's original value, as evidenced by both consistent cases and counterexamples. The in_bucket examples confirm toggling when the cell is 1, while cross_feedback counterexamples show toggling even when the cell is 0, invalidating the original claim that the rule only applies to 1s. The rule is universally triggered by the 'g1' glyph action, with no exceptions or conditions on the cell's initial state.

## P10-004

Clicking a cell with glyph 'g3' flips its value from 1 to 0 when the before state indicates the cell is 1. The rule applies to cells with glyph 'g3' and checks the cell's value before the click. If the cell is 1, it becomes 0; if 0, it becomes 1. The effect is isolated to the clicked cell, with no changes to neighbors.

## P10-005

When the action is D (glyph g1) and the original value of D is 1, the next state sets D to 0. The rest of the board remains unchanged, as the rule applies only to the clicked cell's original value and does not affect neighbors in this case.

## P10-006

When the action is 'E' (glyph g2) and the clicked cell is 1, set the clicked cell to 0 and its right neighbor (F) to 1. This rule applies based on the clicked cell's value before the action, flipping E and affecting F independently of other cells.

## P10-007

Clicking 'E' (glyph 'g2') flips it from 1 to 0 when the clicked cell is 1. Neighbor 'F' is updated based on the original clicked value (before flip) and original neighbor value. The neighbor_table is (clicked, neighbor) = 00→1, 01→1, 10→1, 11→1. This rule resolves cross_feedback counterexamples where (0,0) → 1 and in_bucket examples where (1,1) → 1. The condition separates cases where E flips and neighbors adjust based on their original state and the clicked value, preserving unaffected cells.

## P10-008

Clicking button F flips it from 1 to 0 if it was previously 1, with no changes to other cells. This rule applies when the cell's value is 1, as evidenced by transitions where the 5th position (F) changes from 1 to 0 while all other positions remain unchanged.

## P10-009

Clicking a button with glyph 'g2' flips the clicked cell and its right neighbor. This is determined by the original values of the clicked cell and its right neighbor, resulting in both being toggled (0→1 or 1→0) regardless of their initial state.

## P10-010

When the action is 'G' (glyph 'g2') and the clicked cell's value is 1, it flips to 0. The rule applies only when the glyph is 'g2' and the clicked cell was 1 before the action, resulting in a direct flip without affecting neighbors.

## P10-011

Clicking a 'g3' glyph cell with value 1 sets the cell and its left neighbor to 0. This applies when the glyph is 'g3' and the clicked cell's original value is 1, based on observed transitions in the effect.

## P10-012

Clicking button H (glyph g1) flips its value regardless of initial state, as evidenced by both in_bucket examples (H=1→0) and cross_feedback counterexamples (H=0→1). The original rule (flipping only when H=1) is invalid, as counterexamples show H=0 also flips to 1. The correct condition is that clicking H (g1) always toggles its value, with no dependency on initial state.

## P10-013

When the action is 'I' (glyph g3) and the cell's value is 1, it flips to 0. The rule applies to glyph g3, toggling the clicked cell's value independently of neighbors.

## P10-014

Clicking a 'g3' glyph cell with value 0 flips it to 1, with no neighbor changes. This rule applies to all 'g3' buttons when their initial state is 0, as observed in transitions where the clicked cell (A) changes from 0→1 independently of neighbors.

## P10-015

When the glyph is 'g3', clicking the button flips the clicked cell and its left neighbor. For example, clicking 'C' (glyph 'g3') toggles cell 'B' and 'C' based on their original values.

## P10-016

When the action is 'B' (glyph 'g1'), the cell flips (0→1 or 1→0) regardless of its state, and neighbors remain unchanged. The rule applies universally, without requiring the cell to be 0 specifically. This contradicts the initial hypothesis but aligns with cross-feedback counterexamples where the cell was 1 before the action and flipped to 0. The rule is triggered solely by the action 'B' (glyph 'g1'), with no dependency on the cell's prior value. Neighbors are unaffected as per the stencil rules.

## P10-017

When the action is 'C' (glyph 'g3') and the cell's value is 0, it flips to 1. The next state matches the before state except for the clicked cell, which becomes 1.

## P10-018

Clicking button D (glyph g1) flips it (0→1 or 1→0) regardless of its initial state. The rest of the cells remain unchanged. This rule is validated by consistent in-bucket examples and cross-feedback, confirming that D's flip is independent of its pre-action value or neighbor interactions. The update applies universally to D, aligning with the task guide's instruction to treat glyph-specific rules as absolute for same-glyph buttons. The condition is that D's glyph is g1, and the update is a toggle of D's value while leaving all other cells untouched. No exceptions or hidden causes are observed in the evidence.

## P10-019

When the action is 'E' (glyph 'g2') and the clicked cell is 0, it flips to 1. The next state is the original state with the clicked cell updated to 1, leaving all other cells unchanged.

## P10-020

When the action is on a cell with glyph 'g2' and the cell's value is 0, the cell flips to 1, with no changes to neighboring cells.

## P10-021

When a cell with glyph 'g2' is clicked, it and its right neighbor are flipped. This is determined by the original state of the clicked cell and its right neighbor, resulting in both being toggled.

## P10-022

When the action is G (glyph g2) and the clicked cell is 0, it flips to 1. The right neighbor H is set to 0. This rule applies regardless of other factors, as evidenced by both consistent cases and counterexamples where neighbor H changes.

## P10-023

When the action is 'I' (glyph 'g3') and the clicked cell is 0, the clicked cell is flipped to 1, and neighbor H is set to 1. The condition is that the action is 'I' (glyph 'g3') and the clicked cell is 0. The update is to flip the clicked cell and set H to 1.

## P10-024

Clicking button H (glyph g1) toggles its value from 0 to 1 and sets its right neighbor (I) to 1, regardless of I's original state. This rule applies when H is 0 before the click, as evidenced by transitions where H changes from 0→1 and I is forced to 1 in all cases.

## P10-025

When the glyph is 'g3' and the clicked cell is 0, flip it to 1. This rule applies to button 'I' (row 3, column 3) in the 3x3 grid, where the state change from '0' to '1' occurs exclusively for the clicked cell, with no neighbor modifications due to the 'self' stencil associated with 'g3'.
