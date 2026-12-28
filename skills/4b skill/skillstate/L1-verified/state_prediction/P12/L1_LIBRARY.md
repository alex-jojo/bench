# L1 Skill Library

## P12-001

When the action is 'D' (glyph 'g2'), the clicked cell and its up neighbor are flipped regardless of their initial values. The rule applies universally, as counterexamples show the effect occurs even when the clicked cell is 0, contradicting the original conditional claim.

## P12-002

Clicking 'A' (glyph g2) flips it regardless of its current state (0→1 or 1→0), with no changes to neighbors. This is confirmed by counterexamples where 'A' transitions from 0→1, contradicting the original rule that only flipped 1→0. The rule must apply universally to all states, as evidenced by both positive examples (1→0) and counterexamples (0→1). The correct condition is that glyph g2 triggers a flip on the clicked cell, with no neighbor effects, consistent with the 'flip' definition (0↔1). The original skill's restriction to 1→0 was incorrect, and the revised rule aligns with observed behavior across all cases.

## P12-003

When the action is 'E' (glyph 'g2') and the clicked cell is 1, the self cell is flipped, and the up and left neighbors are flipped if they were 1. This rule is validated by consistent in_bucket examples and confirmed by cross_feedback counterexamples where the clicked cell is 0, preventing unintended flips.

## P12-004

Clicking a 'g1' cell flips its value (0→1 or 1→0), and its right and lower neighbors are flipped (0→1 or 1→0) regardless of their original state. This rule applies when the cell's glyph is 'g1', and the action is 'B' (or any 'g1' cell). The observed counterexamples indicate that neighbors are flipped, not set to 1. The initial rule incorrectly claimed neighbors were forced to 1, but the correct behavior is consistent with flipping.

## P12-005

When a button with glyph 'g1' is clicked, the clicked cell is flipped (0→1 or 1→0), and its right neighbor is flipped based on the original values: if the clicked cell was 1 and the neighbor was 0, the neighbor becomes 1; if the clicked cell was 1 and the neighbor was 1, the neighbor becomes 0.

## P12-006

Clicking a 'g1' glyph toggles the cell's value and sets its down neighbor based on the neighbor_table entry for (clicked, neighbor). The neighbor_table entry for (0,1) is 1, as evidenced by the cross_feedback counterexample where B=0 (clicked) and E=1 (neighbor) remain unchanged, aligning with the skill's claim. However, the absence of the full neighbor_table leaves the rule's exact mechanism uncertain for other (clicked, neighbor) pairs. The skill's condition is validated by the in_bucket example (B=1 → 0, E=0 → 1) and the cross_feedback case (B=0 → 0, E=1 → 1), but unobserved cases (e.g., (1,0), (1,1)) remain open. The rule applies only to 'g1' glyphs and their down neighbors, as per the task's constraints.

## P12-007

When the action is 'C' (glyph 'g3') and the clicked cell is 1, it flips to 0. No neighbors are affected, as the stencil is 'self' and the clicked cell's value is 1 before the action.

## P12-008

When the action is E (glyph g2) and the clicked cell's value is 1, flip the left neighbor (D) and the self (E) to 0.

## P12-009

When the action is E (glyph g2) and the cell's value is 1, it becomes 0. The rule applies to cells with glyph g2, flipping their value regardless of neighbors, as evidenced by the consistent transformation of E from 1 to 0 in both observed states.

## P12-010

Clicking a button with glyph 'g1' flips the clicked cell and the cell directly below it if the neighbor is 0. The condition is that the button's glyph is 'g1', and the next state is computed by flipping the clicked cell and its downward neighbor based on their original values (neighbor flips only if it is 0). The update for 'g1' is: clicked cell flips, neighbor flips if it is 0 (0→1). The condition separates in_bucket examples (neighbor is 0) from counterexamples (neighbor is 1). The rule applies independently of the goal and remaining clicks, with unaffected values preserved.

## P12-011

When the action is F (glyph g1) and the clicked cell's value is 1, it flips to 0. Neighbors are updated based on their original state and the clicked cell's original value using the neighbor_table_00_01_10_11 rule. For (clicked=1, neighbor=1), the neighbor remains 1. The condition separates consistent cases (e.g., F=1 → 0, neighbor I=1 → 1) from contradicted cases (e.g., F=1 → 0, neighbor I=0 → 1). The exact update is: flip clicked cell to 0, apply neighbor_table to affected neighbors using original values.

## P12-012

When the action is clicking a cell with glyph 'g3', flip its own value.

## P12-013

When the action is 'H' (glyph 'g3'), the cell 'H' flips its value from 1 to 0 or 0 to 1, regardless of its prior state. This rule applies specifically to the 'g3' glyph, as observed in transitions where the only change is the flip of the clicked cell's value.

## P12-014

When the action is taken on a cell with glyph 'g1' and the cell's value is 1, it flips to 0. This rule is confirmed by transitions where button I (glyph 'g1') changes from 1 to 0 in all cases, with no neighbor modifications.

## P12-015

Clicking 'D' (glyph g2) flips the clicked cell (D) and the cell above (A) regardless of their initial values. The rule applies universally for glyph g2, not conditionally on the clicked cell's state. Counterexamples demonstrate that 'A' remains unchanged when 'D' is clicked, invalidating claims of conditional behavior. The correct condition is the glyph being g2, triggering a direct flip of D and A without dependency on their initial values. Other cases remain unverified but are not required to be specified.

## P12-016

Clicking a button with glyph 'g2' flips its value. When action 'A' is performed, the clicked cell (A) is flipped from 0 to 1 if it was 0, or 1 to 0 if it was 1. This rule applies independently of neighboring cells, as all transitions show only the clicked cell changing.

## P12-017

When the action is on button B (glyph g1) and the clicked cell is 0, the clicked cell is flipped to 1, and its right and down neighbors are set to 0 if they were 1.

## P12-018

When a cell with glyph 'g1' is clicked, its value flips (0→1 or 1→0). The right and down neighbors are updated based on the original clicked value and original neighbor value: if (clicked, neighbor) = (0,1), neighbor becomes 0; if (clicked, neighbor) = (1,0), neighbor becomes 1. This rule aligns with in_bucket examples and corrects the cross_feedback counterexample by clarifying that (0,0) and (1,1) cases leave neighbors unchanged.

## P12-019

When the action is 'B' (glyph 'g1') and the clicked cell is 0, the clicked cell is flipped, and the down neighbor (E) is flipped based on the original (clicked, neighbor) pair using the neighbor_table_00_01_10_11 rule. The neighbor's final value depends on the original clicked and neighbor states, not the updated ones. The condition is that the clicked cell is 0, and the neighbor's update is determined by the original values, not the post-click state. This rule accounts for all consistent cases and resolves contradictions in counterexamples by strictly applying the neighbor_table logic.

## P12-020

When a g2 button is clicked and its value is 0, the clicked cell, its up neighbor, and its left neighbor are flipped to 1.

## P12-021

When the action is on a g2 glyph and the clicked cell is 0, the clicked cell and the cell above it are flipped. This rule is derived from the observed effect where clicking E (g2, 0) caused E and B (above) to change from 0 to 1, aligning with the state_diff and next_state transitions.

## P12-022

Clicking button B (glyph g1) when it is 0 flips it to 1, with no changes to neighboring cells. This rule applies specifically to the action 'B' when the before state of B is 0, resulting in a state where B becomes 1 and all other cells remain unchanged.

## P12-023

When the glyph is 'g3', clicking the cell toggles its value (0→1 or 1→0) regardless of its initial state. This is confirmed by in_bucket examples where 'C' (a 'g3' glyph) flips from 0→1 or 1→0, matching predictions. Cross_feedback shows no counterexamples, validating the rule's consistency. The condition is 'glyph == g3', and the update is a value flip for the clicked cell, with no neighbor changes.

## P12-024

When clicking a cell with glyph 'g2' and its value is 0, the cell is flipped to 1, and no neighboring cells are modified.

## P12-025

Clicking 'E' toggles its state (0 to 1 or 1 to 0) regardless of its previous value, with no changes to other cells. The glyph 'g2' dictates this rule, and the effect is determined solely by the clicked cell's state before the action, without affecting neighbors or other cells.

## P12-026

When the action is F (glyph g1) and the clicked cell is 0, the clicked cell flips to 1, and the down neighbor (I) flips from 1 to 0. This rule applies because the clicked cell's value is 0, triggering a flip, and the down neighbor's value (1) is modified based on the glyph's neighbor_table entry for (0,1).

## P12-027

When the action is on a cell with glyph 'g1' and the cell is 0, it becomes 1. No other cells are changed.

## P12-028

When the action 'G' (glyph 'g3') is applied, the clicked cell flips its value (0→1 or 1→0), and its neighbors remain unchanged. This rule applies regardless of the clicked cell's original value.

## P12-029

When the action is H and the current value of H is 0, it is flipped to 1. This update applies exclusively when H is 0, with no neighbor interactions, as per the stencil rules. The condition is met only when the before-state of H is 0 and the action is H, resulting in a flip to 1. Other cases (H=1) are untested and remain open, as no rule governs H=1 transitions.

## P12-030

Clicking button 'I' (glyph 'g1') toggles the clicked cell's value (0↔1) without affecting neighbors. The rule applies universally regardless of the clicked cell's initial state, as evidenced by both positive examples (0→1) and counterexamples (1→0). The condition is that the clicked cell is toggled, and neighbors remain unchanged. The rule is consistent across all observed cases, with no exceptions identified.
