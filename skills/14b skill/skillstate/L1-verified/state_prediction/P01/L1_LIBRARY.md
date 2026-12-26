# L1 Skill Library

## P01-001

When clicking button B (glyph g3), if the clicked cell is 1, flip the clicked cell and its left neighbor (A). This rule applies to the observed transition where the before state had B=1 and A=1, resulting in both flipping to 0 while other cells remain unchanged. The rule does not specify behavior when the clicked cell is 0, leaving such cases unobserved and uncertain.

## P01-002

When the action A (glyph g1) is clicked and the clicked cell's value is 1, it flips to 0, with no changes to other cells. This is inferred from all observed transitions where the before state had the first cell (A) as 1, and the next state only changed that cell to 0, leaving others unchanged. The condition is testable by checking if the clicked cell (A) is 1 in the before state.

## P01-003

When the action is C (glyph g3), if the clicked cell (C) is 1, flip it and its left neighbor (B). This is inferred from transitions where clicking C (which is 1) changes both B and C from 1 to 0, while other cells remain unchanged. The condition is testable by checking the clicked cell's value before the action; if it is 1, apply the flip to the clicked cell and its left neighbor. Other cases (e.g., clicked cell is 0) are not observed and remain tentative.

## P01-004

When the action is D (glyph g3), if the clicked cell (D) is 1, it flips to 0. The observed transitions consistently show that clicking D changes it from 1 to 0, with no evidence of neighbor effects. Since all provided before states have D as 1, the condition is testable as 'clicked cell is 1', and the next state is computed by flipping D to 0. Cases where D is 0 are not covered by the data and remain tentative.

## P01-005

When a g2 button is clicked, flip the clicked cell and its right neighbor regardless of the clicked cell's value. This applies to all g2 buttons, as their glyph determines the rule, and the transition does not depend on the clicked cell's value being 1. The condition is simply that the button is a g2 and is clicked, with the effect flipping the clicked cell and its right neighbor. This rule is supported by both the in_bucket examples and cross_feedback counterexamples, where clicking a g2 button (E) consistently flips E and F, irrespective of E's original value.

## P01-006

Clicking a g2 button (like E) flips the clicked cell and its right neighbor (F) only if the clicked cell was 1 before the click. This is confirmed by in_bucket examples where E=1 triggered E→0 and F→opposite. Counterexamples in cross_feedback where E=0 but flipped (e.g., E→1 or F→1) violate the 'only if clicked cell was 1' condition. The rule strictly depends on the pre-click value of the clicked cell, with no effect when it is 0. Cases where E=0 and flips are invalid, confirming the condition separates valid and invalid transitions.

## P01-007

When the action is F (glyph g2), if the clicked cell's value is 1, flip it to 0. The next state is computed by changing the clicked cell (F) from 1 to 0 while leaving all other cells unchanged. This rule applies when the before state has F as 1, as observed in all provided transitions where clicking F results in a state change only at position 5 (F) from 1 to 0.

## P01-008

When a button with glyph g2 is clicked, the effect depends on the original value of the clicked cell. If the clicked cell was 1, both the clicked cell and its right neighbor are flipped. If the clicked cell was 0, only the clicked cell is flipped. This condition explains the in_bucket examples (both flipped when G=1) and the cross_feedback counterexamples (only G flipped when G=0). The original rule failed to account for the pre-click state of the clicked cell, which determines the extent of the update.

## P01-009

When the action 'G' (glyph g2) is clicked and the clicked cell's value is 1, flip the clicked cell (G) and its right neighbor (H). This rule applies to all observed transitions where the clicked cell was 1, flipping both itself and the right neighbor, with no other cells changing. The condition is testable by checking the clicked cell's value before the action; if it is 1, the effect occurs. Other cases (e.g., clicked cell is 0) are not observed and remain open.

## P01-010

When the button H (glyph g1) is clicked, it flips its own value from 0 to 1 or 1 to 0, as observed in all provided transitions where the H cell (index 7) changes from 1 to 0. The rule applies unconditionally to the clicked cell, with no effect on neighbors, based on the consistent self-flip pattern across examples. This is tentative as the data only shows H transitioning from 1 to 0, but the rule generalizes to flipping the cell regardless of its initial state.

## P01-011

Clicking button I (glyph g1) flips its own value (0 to 1 or 1 to 0) regardless of its initial state. The transition applies unconditionally to the clicked cell, with no effect on neighbors. This rule reconciles both the in_bucket examples (where I=1 flipped to 0) and cross_feedback counterexamples (where I=0 flipped to 1). The original claim restricting flips to I=1 is invalid, as all observed transitions involve a flip regardless of the clicked cell's prior state.

## P01-012

When clicking a g3 button (like B), if the clicked cell is 1, flip the clicked cell and its left neighbor (A). This is inferred from transitions where clicking B (value 1) changed A and B, with no other cells altered. The rule is tentative as it only applies to cases where the clicked cell is 1, and no examples with clicked cell 0 are provided.

## P01-013

When the action is A (glyph g1), the clicked cell flips its value (0 to 1 or 1 to 0). This applies unconditionally to the clicked cell (self stencil), with no effect on neighbors. The rule is triggered regardless of the clicked cell's initial value, and the effect is a single-bit flip at position 0 (A).

## P01-014

When the action is C (glyph g3), if the clicked cell (C) is 1, flip it to 0 and flip its left neighbor (B) from 0 to 1 or 1 to 0. The next state is computed by toggling the clicked cell and its left neighbor, with all other cells unchanged. This rule applies when the clicked cell is 1; cases where the clicked cell is 0 are tentative as no examples are provided.

## P01-015

When the action is B (glyph g3) and the clicked cell is 0, the cell is flipped to 1, with no changes to other cells. This rule applies to the observed transitions where B's value was 0 before the action, resulting in a toggle to 1 while all other cells remain unchanged. The condition is testable by checking if the clicked cell (B) was 0 in the before state.

## P01-016

When a g3 button is clicked, the clicked cell toggles (0→1 or 1→0). If the clicked cell is 1, the left neighbor (B) also toggles. This explains both the consistent in_bucket cases (where C was 0, affecting only itself) and the counterexamples (where C was 1, altering B). The rule depends on the clicked cell's value, aligning with the task guide's note that 0 and 1 clicks may differ for the same glyph. Unobserved cases, like other neighbor effects when C is 1, remain open.

## P01-017

When the action D (glyph g3) is clicked, if the clicked cell's value is 0, it flips to 1. This is inferred from transitions where the before state had 0 at position 3 (cell D), and the next_state changed it to 1, with no other cells modified. The condition is testable by checking the clicked cell's value before the action; if it is 0, the update applies. Other cases (e.g., clicked cell is 1) are not observed in the provided data and remain tentative.

## P01-018

Clicking button E (glyph g2) when its value is 0 flips it to 1 and leaves all other cells unchanged. The rule applies only when the clicked cell is 0, as all observed transitions involve E changing from 0 to 1 with no other state modifications. Counterexamples where E was 1 before the action show no contradiction because the rule explicitly excludes such cases. The condition is validated by consistent in-bucket examples where E=0, and cross-feedback counterexamples involve E=1, which fall outside the rule's scope. No other conditions are supported by the evidence.

## P01-019

When the clicked cell (F) has a value of 0 and glyph g2, it flips to 1. The next state is computed by changing the clicked cell from 0 to 1, with no effect on neighbors. This rule applies unconditionally to all observed cases where the clicked cell is 0, as all transitions show the same update pattern.

## P01-020

When the action is G (glyph g2) and the clicked cell is 0, flip it to 1 and leave all other cells unchanged. This is determined by observing that in both transitions, the clicked cell (G) changes from 0 to 1 while all other cells remain the same, indicating a self-only stencil and a flip operation triggered by the cell's initial state being 0.

## P01-021

When the action is H (glyph g1) and the clicked cell's value is 0, toggle it to 1, leaving all other cells unchanged. This rule applies because all observed transitions show H's state changing from 0 to 1 without affecting neighbors, indicating a self-only stencil and a condition on the clicked cell's initial value. Other cases, such as when H is 1, are not covered by the provided data and remain tentative.

## P01-022

Clicking a g1 button (like I) toggles the clicked cell's value (0→1 or 1→0). The condition is that the action is performed on a g1 button, regardless of the clicked cell's initial value. The update flips the clicked cell's bit and leaves others unchanged. Positive examples show 0→1 flips when the cell is 0, while counterexamples reveal 1→0 flips when the cell is 1, confirming the toggle rule. The original hypothesis incorrectly restricted the condition to 0, but the full rule applies universally to g1 buttons.
