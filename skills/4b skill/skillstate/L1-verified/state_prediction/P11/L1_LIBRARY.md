# L1 Skill Library

## P11-001

When the clicked cell is 1 (for glyph 'g3'), flip the clicked cell and its right neighbor if the neighbor is 0. This rule applies only to glyph 'g3', with the condition that the neighbor must be 0 for the right neighbor to flip, based on the original state before the click. The clicked cell always toggles regardless of the neighbor's state. The rule is validated by in_bucket examples where the clicked cell is 1 and the neighbor is 0, and contradicted in cross_feedback cases where the neighbor is 1 or the clicked cell is 0, leading to incorrect flips. The condition is strictly based on the clicked cell's value and the neighbor's original state, with no exceptions or hidden causes.

## P11-002

When the action is on a cell with glyph 'g3' and the before state value is 1, the cell flips to 0 and its immediate neighbor (if within bounds) changes from 0 to 1. This rule applies independently of other cells, with neighbor updates determined by the (clicked, neighbor) pair (1, 0) → 1 in the neighbor_table.

## P11-003

When button B (glyph g1) is clicked, the left neighbor A and the cell two positions down and to the right (D) are flipped based on their original values and the clicked cell's original value via the neighbor_table_00_01_10_11 rule. If the clicked cell (B) is 0, A and D are flipped according to the 00, 01, 10, 11 entries. If B is 1, only D is flipped according to the 10, 11 entries. The update preserves unaffected cells, with A and D's final state determined by their original values and the clicked cell's value through the neighbor_table lookup. The condition is that the clicked cell's original value determines the neighbor_table lookup, with A and D's state derived from their original values and the clicked cell's value.

## P11-004

When the action is 'B' (glyph g1) and the before state of 'B' is 1, the next state sets 'B' to 0, leaving all other cells unchanged. This rule applies specifically to glyph g1 clicks on the 'B' cell when it is 1 before the action, with no effect on neighboring cells.

## P11-005

When clicking a button with glyph 'g2' and the cell's value is 1, it flips to 0 with no neighbors affected. This rule aligns with all in_bucket examples where 'g2' with value 1 consistently transitions to 0, leaving other cells unchanged. The cross_feedback uncertain case (cell value 0) remains untested, as the rule only specifies behavior for 'g2' when the cell is 1. The condition is 'glyph'='g2' and 'value'=1; the update is flipping the clicked cell to 0, with all neighbors unchanged. Other scenarios (e.g., cell value 0) are unobserved and unspecifiable.

## P11-006

When the action is D (glyph g2), the cell is flipped (0→1 or 1→0) regardless of its original value. This rule applies universally for D (glyph g2), with no exceptions. The counterexample in cross_feedback contradicts the original skill's claim that the rule only applies when the cell is 1, proving the rule must apply regardless of the cell's state. The stencil for D is self, so no neighbors are affected. The rule is confirmed by consistent examples where D flips, and the counterexample reveals the flaw in the original hypothesis.

## P11-007

When the action is E (glyph g2) and the cell is 1, it becomes 0. This is determined by the original state of the cell before the action, flipping its value from 1 to 0.

## P11-008

Clicking a cell with glyph 'g1' flips its value (0→1, 1→0). If the cell's original value is 1, neighbor E becomes 0. If the cell's original value is 0, neighbor E becomes 0. Other cells remain unchanged. Stencils: E (left). No self-flip beyond value change. No chained effects. All updates apply simultaneously using original board values. A recorded attempt earns 1 for matching its goal and 0 otherwise. No intermediate reward. Rule applies independently of goal or remaining clicks. Flip means 0→1 and 1→0. Stencil names: E (left). Compound stencil: down_right (E and H separately). Neighbor_table_00_01_10_11: (0,0)→0, (0,1)→0, (1,0)→0, (1,1)→0. No other cells are affected. Rule applies only to E when glyph is 'g1'.

## P11-009

Clicking button F (glyph g1) flips the cell's value from 1 to 0 when the cell is 1. The rule applies to glyph g1, testing if the clicked cell is 1 before the action, and toggles it to 0. Neighbors are unaffected in this case.

## P11-010

Clicking button G (glyph g1) flips its value. When the glyph is g1, the clicked cell is toggled (0→1 or 1→0) regardless of its initial state. This is confirmed by transitions where the clicked cell (position 6) changes from 1→0 in all cases, indicating a direct flip based on the glyph.

## P11-011

When the glyph is 'g3', clicking the cell flips the cell and its right neighbor if the clicked cell was 1. If the clicked cell was 0, the right neighbor remains unchanged. The clicked cell is always flipped regardless of its original state. The right neighbor is flipped only when the clicked cell was 1 and the right neighbor was 0. If the clicked cell was 1 and the right neighbor was 1, the right neighbor remains 1. If the clicked cell was 0 and the right neighbor was 1, the right neighbor remains 1. If the clicked cell was 0 and the right neighbor was 0, the right neighbor remains 0. The clicked cell is always flipped, and the right neighbor is flipped based on the clicked cell's original state and the right neighbor's original state. This rule accounts for both positive examples and counterexamples by considering the original states of the clicked and right neighbor cells. The rule is derived from the observed behavior in the in_bucket and cross_feedback examples, where the right neighbor's state and the clicked cell's state determine whether it is flipped. The rule is consistent with the in_bucket examples and the cross_feedback counterexamples, as it explains the discrepancies in the right neighbor's state changes. The rule is the only condition that separates the positive examples from the counterexamples, as it accurately predicts the outcomes in both scenarios. The rule is supported by the evidence and accounts for all observed cases. The rule is the correct condition that explains the behavior of the 'g3' glyph in the given context.

## P11-012

When the action is H (glyph g3) and the clicked cell is 1, it flips to 0. The rule applies only when the clicked cell's value is 1, resulting in a direct flip without affecting neighbors.

## P11-013

Clicking a cell with glyph 'g3' flips its value regardless of its initial state, leaving other cells unchanged. This applies when the clicked cell is 'I' (third row, third column), as observed in all transitions where 'I' changes state, even when its initial value is 0.

## P11-014

When the action is performed on a button with glyph 'g3' and the clicked cell's value is 0, the clicked cell becomes 1 and its right neighbor (B) becomes 0. This rule applies based on the clicked cell's original state and the neighbor's original value, as observed in the transitions where A (g3) flips from 0 to 1 and B (g1) flips from 1 to 0.

## P11-015

When the action is taken on a cell with glyph 'g3' and the cell's value is 0, it flips to 1. The next state is the original state with only the clicked cell updated, as no neighbors are affected by this rule.

## P11-016

Clicking button B (glyph g1) toggles its value (0→1, 1→0) independently of its state, leaving all other cells unchanged. This rule is validated by in_bucket examples (where B=0→1, B=1→0) and contradicted by cross_feedback cases (e.g., B=1→0), revealing the initial skill's incomplete description. The correct condition is that g1 buttons always toggle on click, regardless of prior state, aligning with observed transitions in both positive and counterexamples.

## P11-017

When the action is 'C' (glyph 'g2'), the clicked cell flips. The down-left neighbor flips if the clicked cell was 1. This rule aligns with 5 in_bucket examples and the counterexample's flipped neighbor (E) when the clicked cell (C) was 1, matching the observed outcome.

## P11-018

When the action is D (glyph g2) and the cell's value is 0, it flips to 1. The next state is the same as the before state except for D, which changes from 0 to 1.

## P11-019

When a cell with glyph 'g2' is clicked and its original value is 0, it becomes 1, and all neighbors remain unchanged.

## P11-020

When the action is F (glyph g1), the cells E (position 4) and I (position 8) are flipped from 0 to 1 if they are 0 in the before state. This rule applies independently of other cells, with no chained effects.

## P11-021

When the action is 'F' (glyph 'g1') and the value of F is 0, it is flipped to 1, with no changes to other cells.

## P11-022

When the glyph is g1 and the clicked cell is 0, flip the clicked cell to 1 and set the right neighbor to 1 if the neighbor was 1, otherwise leave it unchanged. The neighbor's final value depends on its original state and the clicked cell's state via the neighbor_table_00_01_10_11 rule. For (0,0), the neighbor remains 0; for (0,1), the neighbor becomes 1; for (1,0) or (1,1), the neighbor remains unchanged. The clicked cell is flipped to 1 regardless of the neighbor's state. The right neighbor is updated based on the original values before the click. The update is applied simultaneously to all cells, with clipped boundaries and no chained effects. The condition is that the glyph is g1 and the clicked cell is 0. The exact update is: flip the clicked cell to 1, and for the right neighbor, set to 1 if it was 1, otherwise leave as 0. Other cases remain unobserved. The rule is validated by the in_bucket examples and contradicted in cases where the right neighbor was 0 and the expected result did not set it to 1. The condition separates consistent cases from contradicted ones by requiring the right neighbor's original value to be 1 for the neighbor to be updated. The rule is applied independently of the goal and remaining clicks. The skill is defined by the observed pattern in the in_bucket examples and cross-validated against the expected outcomes. The final rule is derived from the consistent cases and the contradiction in the second example, which indicates that the right neighbor's original value determines its final state. The skill is confirmed to be accurate for the consistent cases and contradicted in others, but the condition remains valid for the observed cases.

## P11-023

When a button with glyph 'g3' is clicked, flip the clicked cell and its right neighbor. The condition is that the glyph is 'g3', and the next state is computed by flipping the clicked cell and the right neighbor.

## P11-024

When the action is on a cell with glyph 'g3' and the before state is 0, the cell flips to 1, and the neighbor (I) is set to 0 regardless of its original value. The rule applies only to the 'down_right' stencil (cell I). Other cells remain unchanged. This is supported by cross-feedback examples where neighbor I changes from 1 to 0, contradicting the initial claim of no neighbor effects. The condition separates cases where the action on 'g3' with before 0 triggers a flip and neighbor update, while other scenarios (e.g., neighbor I=0) remain consistent with the rule.

## P11-025

Clicking a cell with glyph 'g3' toggles its value (0→1, 1→0) and leaves neighbors unchanged. This applies when the action targets 'I' (glyph 'g3'), regardless of the before state's value. The counterexample shows that when 'I' is 1, it flips to 0, confirming the toggle behavior. The rule is consistent with all observed cases, including the counterexample, which invalidates the original hypothesis of only flipping 0→1. The condition is 'g3' glyph and 'I' action, with the update being a value toggle for the clicked cell.
