# L1 Skill Library

## P11-001

When the action is on a cell with glyph g3 (like A), if the clicked cell's value is 1, flip the clicked cell and its neighbor (B). The next state is computed by flipping both the clicked cell (index 0) and its immediate neighbor (index 1) in the state_order, leaving all other cells unchanged. This rule applies only when the clicked cell is 1; cases where it is 0 are not covered by the observed transitions.

## P11-002

Clicking a g3 button (like A) when its value is 1 flips it to 0 and may alter neighboring cells based on predefined rules. However, observed counterexamples show that other cells (e.g., B) sometimes change despite the rule claiming they remain unchanged. This inconsistency suggests the transition rule for g3 involves neighbor updates dependent on the clicked cell’s original value. The positive example (before: 110000000, action A, next: 010000000) aligns with flipping A from 1 to 0, but counterexamples reveal neighbor changes (e.g., B flipping from 0 to 1) when the clicked cell was 1. This implies the rule must include neighbor updates, which were omitted in the original claim. The skill’s current formulation is incomplete, as it does not account for neighbor interactions defined by the glyph’s transition rules.

## P11-003

When clicking button B (glyph g1), if the clicked cell's value is 1, flip the clicked cell (position 2) and the cell at position 5 (E). This applies when the before state has B=1, resulting in changes to positions 2 and 5 from 1 to 0, with all other cells unchanged. However, counterexamples show inconsistencies, such as cases where E remains unchanged or B flips without E flipping, suggesting the rule may depend on additional factors like neighbor values not captured in the provided data.

## P11-004

When the action is B (glyph g1) and the clicked cell is 1, flip it to 0, leaving all other cells unchanged. This applies to transitions where the before state has the clicked cell (position 1) as 1, and the effect is a single flip at that position without affecting neighbors.

## P11-005

Clicking button C (glyph g2) flips the clicked cell from 1 to 0 when it is in state 1, with no effect on neighboring cells. This rule applies unconditionally to all observed transitions where the clicked cell was initially 1, as all examples show the third position (C) changing from 1 to 0 while other cells remain unchanged. The condition is testable by checking if the clicked cell's value is 1 in the before state, and the effect is computed by flipping that cell to 0, leaving all others as-is. Other cases (e.g., when the clicked cell is 0) are not observed and remain open.

## P11-006

Clicking a g2 button (like D) flips its state regardless of its prior value. The condition is that the action is on a g2 button, and the effect is flipping the clicked cell (D) between 0 and 1, as observed in both cases where D was 1 (flipping to 0) and 0 (flipping to 1). The original claim that the rule applies only when D=1 is contradicted by counterexamples where D=0 and the flip occurred, showing the condition must be independent of the cell's prior state.

## P11-007

When the action is E (glyph g2) and the clicked cell is 1, flipping it to 0 with no changes to neighboring cells. The condition is that the clicked cell's value is 1, and the effect is a self-only flip from 1 to 0, as all observed transitions involve E starting as 1 and ending as 0 without affecting other cells.

## P11-008

When the action is F (glyph g1), if the clicked cell is 1, flip the clicked cell and its down neighbor (cell I). This rule applies to the observed examples where the clicked cell was 1, causing both the clicked cell (F) and the cell directly below it (I) to flip from 1 to 0. Other cases, such as when the clicked cell is 0, are not covered by this rule and remain tentative.

## P11-009

Clicking button F (glyph g1) toggles its value from 1 to 0 when the cell is 1, with no effect on neighbors. The condition is that the clicked cell is 1, and the update applies only to the clicked cell, leaving all others unchanged.

## P11-010

Clicking button G (glyph g1) toggles its value (0↔1) regardless of its initial state, affecting only the clicked cell (self stencil). The condition is that the clicked cell (G) is either 0 or 1, with no effect on other cells. This reconciles the in_bucket examples (G=1→0) and cross_feedback counterexamples (G=0→1), as both cases involve toggling the clicked cell's value. The original hypothesis incorrectly restricted the rule to G=1, but evidence shows the toggle applies universally to G's value.

## P11-011

When the action H (glyph g3) is clicked, if the clicked cell is 1, flip the clicked cell (H) and its right neighbor (I). This is supported by the in_bucket examples where H=1 results in H and I flipping. However, cross_feedback counterexamples show inconsistencies, such as H=1 but I not flipping, or H=0 with unintended flips. These contradictions suggest the rule may have exceptions or additional conditions not captured by the current data. The condition remains testable by checking H's value before the click, but uncertainty persists due to conflicting observations.

## P11-012

When the action is H (glyph g3) and the clicked cell is 1, flipping it to 0 while also flipping the right neighbor (I) from 0 to 1 if the original value of I is 0. This rule reconciles the in_bucket examples (where I remains 1 or 0 consistently) with cross_feedback counterexamples (where I flips from 0 to 1). The condition hinges on the clicked cell being 1 and the neighbor's original value, aligning with the task guide's requirement for simultaneous updates using original board states. The observed discrepancy arises from unstated neighbor dependencies in the original rule, which this revised condition explicitly addresses.

## P11-013

When the action is I (glyph g3), the clicked cell flips its value regardless of its initial state. This is supported by the in_bucket examples where clicking I (1→0) and the counterexample where clicking I (0→1) both align with a flip rule. The original hypothesis incorrectly restricted the flip to 1→0, but the counterexample confirms the rule applies universally. The update affects only the clicked cell, leaving neighbors unchanged.

## P11-014

Clicking button A (glyph g3) flips the clicked cell (A) unconditionally and flips the right neighbor (B) only if the clicked cell was 0 and the neighbor was 1. This is supported by in_bucket examples where A=0 and B=1 resulted in both flipping, and cross_feedback counterexamples where A=0 and B=0 or A=1 (regardless of B) did not trigger B's flip. The revised rule aligns with all observed cases, distinguishing between scenarios based on the clicked cell's original value and the neighbor's state.

## P11-015

Clicking button A (glyph g3) flips the clicked cell from 0 to 1 if it is 0, leaving all other cells unchanged. This applies when the before state has a 0 in position 0 (the clicked cell), as observed in all provided transitions where the clicked cell was 0 and flipped to 1. The rule does not specify behavior if the clicked cell is 1, making this condition tentative for other cases.

## P11-016

Clicking button B (glyph g1) flips it from 0 to 1 when its value is 0, with no changes to other cells. The condition is that the clicked cell (B) is 0, and the effect is to set it to 1 while leaving all other cells unchanged.

## P11-017

When the action is clicking a button with glyph g2 (like C) and the clicked cell is 0, flip it to 1. This rule applies to all instances where the clicked cell is 0, as seen in the transitions where the third cell (C) changes from 0 to 1 without affecting neighbors. The condition is testable by checking the clicked cell's value before the action, and the update is computed by flipping the clicked cell's state while leaving others unchanged.

## P11-018

When clicking button D (glyph g2), the clicked cell flips its value (0 to 1 or 1 to 0) and no other cells are affected. This is supported by the in_bucket examples where the clicked cell was 0 and flipped to 1, and the cross_feedback counterexample where the clicked cell was 1 and flipped to 0. The rule applies universally to all states of the clicked cell, as the effect depends solely on the cell's current value, not on any external conditions. The consistency across both groups confirms the update mechanism, leaving other cases open for further observation.

## P11-019

When the action E (glyph g2) is clicked and the clicked cell is 0, it flips to 1. This is inferred from all transitions where the before state had E as 0, and the next_state flipped it to 1 with no changes to neighbors. The condition is that the clicked cell is 0, and the effect is to toggle it to 1. Other cases (e.g., if E were 1) are not observed in the provided data and remain tentative.

## P11-020

Clicking a g1 button (like F) toggles itself and the cell directly below (I) if the clicked cell is 0. The condition is that the clicked cell is 0, and the effect is flipping both the clicked cell and the cell at position 8 (I).

## P11-021

When clicking a g1 button (like F), if the cell's value is 0, it flips to 1, and all other cells remain unchanged. This rule applies based on the observed transitions where the clicked cell was 0 and only its value changed, with no effect on neighbors. The condition is testable by checking the clicked cell's value before the action, and the update is computed by toggling the clicked cell's state while leaving others as-is. Other cases (e.g., clicking a 1) are not covered here and remain open.

## P11-022

When the action is G (glyph g1), if the clicked cell's value is 0, it becomes 1; if it is 1, it becomes 0. This toggles the clicked cell's state independently, with no effect on neighboring cells. The condition is determined by the clicked cell's original value, and the update applies only to the clicked cell, leaving all others unchanged.

## P11-023

When the action is H (glyph g3), flip the clicked cell (H) regardless of its previous state. Additionally, if the clicked cell was 0, flip the right neighbor (I) only if it was 1. This condition explains the observed behavior, as all positive examples involved H=0 and I=1, while counterexamples either had H=1 or I=0, preventing the neighbor flip.

## P11-024

When the action is H (glyph g3) and the clicked cell is 0, flip it to 1. If the neighbor I (position 9) is 1, it also flips to 0. This condition aligns with in_bucket examples where H=0 toggled to 1 without affecting I (when I=0), and explains counterexamples where I=1 changed to 0 when H=0 was clicked. The rule depends on both the clicked cell's value (0→1) and the neighbor I's original value (1→0). Other neighbors remain unaffected as no evidence contradicts this.

## P11-025

When the action is I (glyph g3), the clicked cell flips (0 to 1 or 1 to 0), regardless of its prior value. This is supported by consistent transitions in in_bucket examples where the cell flipped from 0 to 1, and the counterexample where it flipped from 1 to 0. The original condition restricting flips to 0-only is invalid, as the counterexample shows the same update applies to 1. The rule applies universally to the clicked cell, with no effect on others.
