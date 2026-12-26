# L1 Skill Library

## P02-001

Clicking a g1 button when its value is 1 flips the clicked cell and the cell directly below it (D).

## P02-002

The rule applies when clicking button A (glyph g1) and the clicked cell is 1, flipping A and the cell directly below it (D). This is supported by consistent examples where A=1 in the before state, and the effect matches. Counterexamples involve A=0 in the before state, where the rule's condition is unmet, yet flips still occur. These cases do not contradict the rule, as the condition explicitly requires the clicked cell to be 1. Unobserved cases (e.g., A=0) remain open, as the rule does not claim exclusivity. The update is valid for the observed data, with no contradictions.

## P02-003

When clicking a button with glyph g3 (like B), if the clicked cell is 1, flip the clicked cell and its right neighbor; if the clicked cell is 0, flip only the clicked cell. This reconciles the positive examples (where B was 1, flipping B and C) with the counterexample (B was 0, flipping only B) and uncertain case (B was 0, flipping only B). The rule separates the groups by the clicked cell's value, leaving other glyph-specific conditions unobserved.

## P02-004

When clicking a button with glyph g3 (like B), if the clicked cell is 1, it flips to 0 and its right neighbor (C) flips from 0 to 1. This rule applies to the observed transitions where the clicked cell (B) is 1, and the right neighbor (C) is 0, resulting in the simultaneous update of B to 0 and C to 1, with all other cells unchanged. The uncertain case in cross_feedback does not contradict this rule, as it involves a pre-action state where B=0, rendering the rule inapplicable.

## P02-005

When the action is clicking button C (glyph g2) and the clicked cell is 1, it flips to 0, leaving all other cells unchanged. This is inferred from the observed transitions where the clicked cell (index 2) changes from 1 to 0 while others remain the same, indicating a self-only stencil with no neighbor effects. The condition is testable by checking if the clicked cell is 1 in the before state.

## P02-006

When the action is clicking a button with glyph g2 (like D), if the clicked cell's value is 1, it flips to 0, and all other cells remain unchanged. This is observed in all provided transitions where the clicked cell (D) was initially 1, resulting in a toggle to 0. The rule is tentative as it lacks examples where the clicked cell starts as 0.

## P02-007

When the action is on a button with glyph g2, flip the value of the clicked cell (self). This rule applies because all observed transitions show that clicking E (glyph g2) toggles its own state from 1 to 0, with no changes to neighboring cells, indicating the 'self' stencil and a flip operation dependent solely on the glyph, not the clicked cell's prior value.

## P02-008

When a button with glyph g1 is clicked and its value is 1, flip the clicked cell and the cell directly below it (if within bounds). This applies to cases where the clicked cell (F) was 1 in the before state, as seen in the in_bucket examples. Counterexamples involve instances where the clicked cell was 0, leading to unintended flips, confirming the rule's condition that the clicked cell must be 1 for the update to occur. The rule is consistent with the observed transitions and separates correctly based on the pre-action value of the clicked cell.

## P02-009

When the action 'F' (glyph g1) is clicked and the clicked cell's value is 1, the clicked cell (F) is flipped from 1 to 0, and the cell directly below it (I) is flipped from 0 to 1. This rule applies unconditionally when the clicked cell is 1, affecting only the clicked cell and its downward neighbor, with no other cells changing. The condition is testable by checking if the clicked cell's value is 1 in the 'before' state.

## P02-010

When the g3 glyph (button G) is clicked and its value is 1, flip the clicked cell (G) and its right neighbor (H). This is supported by seven consistent examples where G=1 before the action, resulting in both G and H flipping. Counterexamples where G=0 before the action are excluded as they do not meet the required pre-action condition for the rule to apply. The rule remains valid for cases where G=1, while counterexamples are not considered violations since they fall outside the defined condition.

## P02-011

When a g3 button is clicked and its value is 1, the clicked cell flips to 0 and the right neighbor (H) flips from 0 to 1. This rule applies based on the observed transitions where the clicked cell (G) was 1, and the right neighbor (H) was 0 before the click. The condition is that the clicked cell is 1, and the effect involves flipping the clicked cell and the right neighbor. Other cases, such as when the neighbor is 1 or the clicked cell is 0, are not covered by this rule and remain tentative.

## P02-012

When the action is H (glyph g1), if the clicked cell is 1, it flips to 0. This rule is tentative as the observed examples only show H being 1 before the action, and the effect consistently changes it to 0, but the general rule for glyph g1 may involve flipping regardless of the initial value.

## P02-013

Clicking button I (glyph g3) flips its value from 1 to 0 when it is 1, with no effect on neighbors. The rule applies only when the clicked cell is 1, as all observed transitions show the cell at position 8 changing from 1 to 0 while other cells remain unchanged.

## P02-014

The action A (glyph g1) flips the clicked cell (A) regardless of its initial value. However, counterexamples show that when A is 1, the cell below (D) also flips, contradicting the initial claim that only A flips. In_bucket examples consistently flip A alone when it starts as 0, while cross_feedback reveals that clicking A when it is 1 triggers an additional flip of D. This suggests the rule depends on the clicked cell's original value: flipping A and D if A was 1, but only A if A was 0. The condition is: if the clicked cell (A) is 1, flip it and the cell directly below (D); if it is 0, flip only A. This separates in_bucket (A=0) from cross_feedback (A=1) cases, explaining both groups.

## P02-015

When the action is B (glyph g3) and the clicked cell is 0, it flips to 1, leaving all other cells unchanged. This rule is tentative as there are no examples where the clicked cell is 1 for this action.

## P02-016

When clicking button C (glyph g2), the clicked cell's value is flipped regardless of its initial state (0 to 1 or 1 to 0), with no effect on neighbors. This is supported by in_bucket examples where C=0 flipped to 1 and cross_feedback counterexamples where C=1 flipped to 0, contradicting the original conditional rule that applied only to 0s. The revised rule unifies both scenarios by removing the 0-specific condition.

## P02-017

When the action is D (glyph g2), if the clicked cell is 0, it flips to 1, and all other cells remain unchanged. This is determined by observing that in all provided transitions, the clicked cell (D) was 0 before the action and became 1 afterward, with no changes to other cells. Counterexamples involve D=1, where the rule does not apply, as it only specifies behavior for when the clicked cell is 0. Cases where D=1 remain unobserved and open.

## P02-018

When the action E (glyph g2) is clicked and the cell's value is 0, it flips to 1, with no changes to other cells. This rule applies unconditionally to all observed transitions where E starts as 0, and the effect is solely the clicked cell's state change, leaving the rest of the grid unchanged.

## P02-019

When the action is clicking button F (glyph g1) and the clicked cell's value is 0, flip it to 1 and leave all other cells unchanged. This is inferred from transitions where the before state has F as 0, and the next_state only changes F from 0 to 1. Since all provided examples have F as 0 before the action, the rule applies conditionally when F is 0, but cases where F is 1 remain untested and tentative.

## P02-020

When the action is G (glyph g3) and the clicked cell is 0, flip it to 1. The rule applies by checking if the clicked cell's value is 0, then setting it to 1 while leaving all other cells unchanged. This is inferred from the transitions where clicking G on a 0-value cell results in a flip to 1, with no effect on neighboring cells, indicating a self-only stencil. Cases where the clicked cell is 1 are not observed and remain tentative.

## P02-021

When the action is H (glyph g1), if the clicked cell (H) is 0, it is set to 1. The next state is computed by flipping the clicked cell from 0 to 1, with no effect on neighbors. This rule applies when the before state has H as 0, as observed in all transitions, though cases where H is 1 are not covered and remain tentative.

## P02-022

The action I (glyph g3) toggles its own state regardless of its initial value. Positive examples show 0→1 flips, while counterexamples reveal 1→0 flips, confirming that the rule applies universally. The initial hypothesis was overly restrictive, but the data demonstrates that clicking I inverts its value irrespective of being 0 or 1. No neighbor changes occur, and the update is isolated to the clicked cell.
