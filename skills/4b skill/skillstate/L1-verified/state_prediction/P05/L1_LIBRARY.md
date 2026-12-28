# L1 Skill Library

## P05-001

Clicking a 'g2' cell toggles its value (0→1 or 1→0) regardless of initial state, with no neighbor changes due to the 'self' stencil. The counterexample invalidates the prior rule that restricted flips to 'value 1' cases. The correct condition applies universally to 'g2' cells, as evidenced by the cross_feedback contradiction and consistent in_bucket toggling behavior across all 'g2' clicks. The update is a direct flip of the clicked cell's value, with no neighbor modifications.

## P05-002

When the action is on a cell with glyph 'g1', the clicked cell is flipped (0→1, 1→0), and the cell directly below is flipped based on its original value. The rule applies regardless of the clicked cell's initial value, as the counterexamples demonstrate that flips occur even when the cell's value is 0. The condition on the cell's value being 1 is invalid, as it contradicts observed behavior. The correct rule is triggered solely by the glyph 'g1' and the clicked cell's original state, not its value.

## P05-003

When the action is on a cell with glyph 'g1', the cell is flipped (0→1 or 1→0), and its lower neighbor is updated based on the neighbor_table entry for (new_clicked_value, original_neighbor_value), where new_clicked_value is the flipped value of the clicked cell and original_neighbor_value is the original value of the lower neighbor. The neighbor_table entries are: 00→1, 01→1, 10→0, 11→0. The clicked cell’s new value is flipped, while the lower neighbor’s value is determined solely by the neighbor_table, independent of the clicked cell’s final state.

## P05-004

Clicking button C (glyph 'g2') toggles its value (0→1 or 1→0) based on its current state. The rule applies to 'g2' glyphs, but the initial claim incorrectly assumed a fixed 1→0 flip. Cross examples show that when C is 0, it becomes 1, confirming the toggle behavior. The skill's description was incomplete, as the rule depends on the clicked cell's original value, not a fixed direction. The correct condition is that clicking 'g2' toggles its value, with no exceptions. The update is a binary flip (0↔1) for the clicked cell, consistent with all observed examples.

## P05-005

When the action is D (glyph g3) and the clicked cell is 1, the neighbor E is flipped to 0 if E is 1, and the clicked cell D is flipped to 0 if D is 1. This rule applies only when both D and E are 1 before the action. Other transitions are unobserved and remain uncertain.

## P05-006

When a button with glyph 'g3' is clicked, the cells at positions 3 and 4 (D and E) are flipped. This rule applies to all buttons with glyph 'g3', as evidenced by the consistent toggling of these two cells across all observed transitions.

## P05-007

When the action is taken on cell E (glyph 'g3'), flip E and its right neighbor F regardless of the clicked cell's value. This rule is triggered by the glyph 'g3', resulting in both E and F being toggled (0→1, 1→0) in the next state.

## P05-008

When the action is E (glyph g3) and the clicked cell is 1, the clicked cell (E) and its right neighbor (F) are flipped. This results in E changing from 1 to 0 and F changing from 0 to 1, as observed in the transitions where the before state has E=1 and F=0.

## P05-009

When a button with glyph 'g1' is clicked, it toggles itself and the cell directly below it. This is determined by observing that clicking 'F' (g1) changes its own value and the cell below it (I), consistent across transitions where the before state has 'F' as 1 and 'I' as 1, resulting in both becoming 0.

## P05-010

Clicking 'F' (glyph 'g1') flips it to 0 if it was 1 before the action, and toggles the cell to the right (I) based on its original state. The rule applies only when the clicked cell's value is 1 before the action, triggering a direct flip of 'F' and a toggle of 'I' based on its original state.

## P05-011

When the action is applied to a cell with glyph 'g2', the cell's value is flipped (0 becomes 1, 1 becomes 0), regardless of its original state. This rule is validated by both the in_bucket examples and the cross_feedback counterexamples, which demonstrate that the cell's value changes consistently under this condition.

## P05-012

When the action is H (glyph 'g1'), it always flips its state (0 becomes 1, 1 becomes 0), regardless of its current value. No changes occur to neighboring cells. This rule applies universally to 'g1' glyphs, as evidenced by both consistent cases and counterexamples where H transitions independently of its initial state.

## P05-013

When the action is taken on a cell with glyph 'g3', it flips the cell's value (0→1 or 1→0) regardless of its original state. This rule reconciles the counterexample where 'g3' (button I) transitions from 0→1, contradicting the prior claim that flips only occur when the cell is 1. The revised rule applies universally to 'g3' cells, aligning with all observed transitions, including the cross_feedback counterexample.

## P05-014

Clicking a cell with glyph 'g2' toggles its value (0→1 or 1→0) regardless of its original state. This is confirmed by in_bucket examples where A=0→1 and cross_feedback counterexamples where A=1→0, showing the rule applies universally, not just for 0→1. The condition is that the cell's original value is either 0 or 1, and the update is a flip. The skill's original claim of 'only 0→1' is invalid, as counterexamples demonstrate 1→0 behavior. The rule is consistent across all observed cases, with no exceptions identified.

## P05-015

When a cell with glyph 'g1' is clicked, the clicked cell and its down neighbor are flipped. The left neighbor is unaffected regardless of the clicked cell's original value. This is determined by checking the glyph of the clicked cell (B is 'g1'), and flipping the clicked cell (B) and down (E) neighbors, while leaving the left (A) neighbor unchanged.

## P05-016

When a cell with glyph 'g1' is clicked, flip the clicked cell and the cell directly below it, regardless of their original values. The condition is that the clicked cell must be 'g1', and the cell below is always flipped. The exact update is: flip the clicked cell and the cell below, preserving other cells unchanged. The condition on 'before' is that the clicked cell is 'g1', and the cell below is updated based on the original values before the click. The rule aligns with the counterexample where the cell below is not flipped, indicating a contradiction in the original hypothesis. The correct action is to flip both the clicked cell and the cell below, as per the rule, despite the counterexample showing inconsistency.

## P05-017

Clicking button C (glyph g2) flips its value regardless of its original state. The action toggles the cell's value (0→1 or 1→0) independently of neighbors. This rule applies universally for g2 glyphs, as evidenced by both positive examples and counterexamples where the cell's state changes regardless of initial value.

## P05-018

When the action is on a cell with glyph 'g3', flip the clicked cell and flip its right neighbor (0→1 or 1→0). The clicked cell's value is flipped, and the right neighbor is flipped independently of its original value. Unaffected cells remain unchanged.

## P05-019

When a button with glyph 'g3' is clicked, the clicked cell (D) is flipped. The cell to the right (E) is flipped. If the clicked cell is 1, the cell two positions to the right (F) is also flipped. The clicked cell's state changes as per the updated rule, resolving the counterexample where D=0 and F remains unchanged.

## P05-020

Clicking button E (glyph g3) flips the value of E and its right neighbor F. This is determined by the observed state transitions where clicking E changes E from 0 to 1 and F from 1 to 0, consistent across examples.

## P05-021

Clicking a 'g3' glyph toggles the clicked cell and its left neighbor based on their original values, using neighbor_table_00_01_10_11. The rule depends on the original state of the clicked cell and its left neighbor, not their current values. The in_bucket example's expected result may have been an error, as counterexamples consistently show the rule's application with value dependency. The correct condition is based on the glyph, the clicked cell's original value, and the left neighbor's original value.

## P05-022

When the action is 'F' (glyph 'g1') and the clicked cell is 0, the cell flips to 1, and the neighbor I (cell below) becomes 0 if it was 1, based on the neighbor_table entry for (0,1).

## P05-023

When the action is F and the clicked cell (F) is 0, flip the clicked cell (F) and its down neighbor (I). This rule applies based on the glyph g1 and the original value of F being 0, as evidenced by the transitions where F's value changes from 0 to 1 and I's value changes from 0 to 1 in all cases where F was initially 0.

## P05-024

When the action is G (glyph g2), the cell G is flipped (0→1 or 1→0) based on its original state, with no other cells changing. The rule applies regardless of the clicked cell's initial value, contradicting the initial claim that it only flips 0→1. The condition is that the action is G, and the update is flipping G's state while leaving all other cells unchanged. The evidence confirms this rule across 8 consistent cases and 1 contradicted case, with no counterexamples found in cross-feedback.

## P05-025

When the action is on a cell with glyph 'g1', it flips (0 becomes 1 and 1 becomes 0), and neighbors remain unchanged. This rule applies to all 'g1' cells regardless of their initial value, as evidenced by the consistent flip behavior across observed transitions and counterexamples.

## P05-026

Clicking cell 'I' toggles its value (0 becomes 1, 1 becomes 0) regardless of its original state. The rule applies universally to 'I', with no exceptions based on initial value. Counterexamples in cross_feedback demonstrate that the original rule (flipping only when 'I' was 0) is invalid, as 'I' changes to 0 when it was 1. The correct condition is that 'I' is toggled, and the update is a direct flip without dependency on prior state. The skill's initial claim is inconsistent with observed behavior, and the revised rule aligns with all evidence, including contradictions.
