# L1 Skill Library

## P04-001

When the action A (glyph g3) is clicked, the clicked cell (A) is flipped from 0 to 1 or 1 to 0, with no effect on neighboring cells. The rule applies unconditionally to the clicked cell, regardless of its prior state, and only the clicked cell's value changes in the next state.

## P04-002

When clicking a g2 button (like B), if the clicked cell is 1, flip the clicked cell and its right neighbor (C). This is observed in transitions where B was 1, leading to changes in positions 1 (B) and 2 (C). The rule applies only when the clicked cell is 1; other cases are not confirmed due to lack of examples with B=0.

## P04-003

When clicking a cell with glyph g2, the rule flips the clicked cell and its right neighbor regardless of their original values. This is supported by all in_bucket examples where the clicked cell (B) and its right neighbor (C) are flipped. The contradicted count may arise from unobserved cases or data inconsistencies, but the provided evidence consistently aligns with this unconditional flipping rule for g2 cells.

## P04-004

When a g3 button is clicked, flip the clicked cell and its left neighbor regardless of the clicked cell's value. This rule aligns with both the positive examples (where clicked cell was 0) and the counterexamples (where clicked cell was 1), as all instances show flipping of the clicked cell and its left neighbor. The initial condition requiring the clicked cell to be 0 was incorrect, as the effect consistently occurs regardless of the clicked cell's state. The observed behavior matches this updated rule, which explains both the in_bucket and cross_feedback cases without contradiction.

## P04-005

When the action E (glyph g3) is clicked, flip the clicked cell (E) and its left neighbor (D), regardless of E's value. This is supported by positive examples where E=1 or 0, and flipping occurs only in E and D. The counterexample shows an unexpected change to H, which violates the rule's scope, indicating it may involve unrelated factors or errors. The rule applies unconditionally to E and D, with no dependency on the clicked cell's state.

## P04-006

When the action is on a g3 button (like E) and the clicked cell is 0, flip the clicked cell and its left neighbor (D for E). This is supported by transitions where the before state has E=0, resulting in E flipping to 1 and D flipping from 1 to 0. Counterexamples involve E=1, where the action still causes flips, but these do not contradict the rule since the condition explicitly requires the clicked cell to be 0. The rule applies only when the clicked cell is 0, leaving cases with E=1 unobserved and open.

## P04-007

When the action is D (glyph g1), if the clicked cell is 1, flip it to 0. This is confirmed by 8 consistent examples where clicking D changes its state from 1 to 0 without affecting neighbors. The rule is tentative for cases where the clicked cell is 0, as no examples in the in_bucket set involve this scenario. Cross_feedback cases with clicked cell 0 show conflicting behavior (flipping to 1), but these are outside the rule's current scope and do not contradict the established condition. The rule applies only when the clicked cell is 1, leaving other cases unobserved.

## P04-008

When the action is F (glyph g2), if the clicked cell (F) is 1, it flips to 0. This is inferred from all observed transitions where F was 1 before the action, resulting in a flip to 0 without affecting other cells. The rule is tentative due to lack of examples where F was 0 before the action.

## P04-009

Clicking button G (glyph g1) flips its value from 1 to 0 when the clicked cell is 1, with no effect on neighbors. The condition is that the clicked cell must be 1, and the transition applies only to this state. Other cases (e.g., clicking g1 when it is 0) are not observed and remain tentative.

## P04-010

When the action is H and the clicked cell (H) is 1, flip H and its right neighbor (I) to 0.

## P04-011

When the action is on a button with glyph g2, the clicked cell (H) and its right neighbor (I) are flipped. This applies regardless of their original values, as the effect consistently changes the clicked cell and its right neighbor. The condition is that the button's glyph is g2, and the update is computed by flipping the clicked cell and its right neighbor in the original state, with all other cells unchanged.

## P04-012

When the action is I (glyph g1) and the clicked cell (I) is 1, flipping it to 0. The effect only modifies the clicked cell itself (stencil 'self'), with no changes to neighbors. This rule applies unconditionally to the observed transitions where the clicked cell's value is 1, as all examples show the same pattern. The condition is testable by checking the before state's 8th position (I) is '1', and the next state is computed by toggling that bit to '0' while leaving all other positions unchanged. This is tentative due to limited examples, but aligns with the observed effect.

## P04-013

When the action is A (glyph g3), if the clicked cell is 0, toggle it to 1 and leave all other cells unchanged. This is inferred from transitions where the first cell (A) changes from 0 to 1, with no effect on neighbors, suggesting a self-only toggle rule for glyph g3 when the cell is 0. The condition is testable by checking the clicked cell's value before the action, and the next state is computed by flipping the clicked cell's value if it was 0, with all other cells remaining the same. This rule is tentative due to limited examples showing only the 0→1 case.

## P04-014

When the g2 button (B) is clicked, it flips itself and its right neighbor (C), regardless of B's value. The original condition (B=0) is contradicted by counterexamples where B=1 yet the effect occurs. The revised rule applies to all clicks on B, but unobserved cases (e.g., other glyphs) remain uncertain.

## P04-015

When the action is C (glyph g3) and the clicked cell (C) is 1, flip the values of B and C. This is determined by observing that in all provided transitions, clicking C (which was 1 in every case) resulted in B and C being flipped. The condition is that the clicked cell (C) is 1, and the effect is to flip B and C simultaneously, as the changes in the next_state consistently show B toggling from 0 to 1 and C toggling from 1 to 0. Other cases where C is 0 are not covered by the given data and remain tentative.

## P04-016

When clicking a g2 button (like B), if the clicked cell is 0, flip it and its right neighbor (C) from their original values. This applies when the clicked cell is 0, and the effect is to change both the clicked cell and the right neighbor (C) from 0 to 1, as observed in the transitions where B was 0 and C was 0 before the click. The rule is conditional on the clicked cell being 0, and the neighbor's value is flipped based on the original values.

## P04-017

When clicking a 'g3' glyph (button C), if the clicked cell is 0, flip it and its left neighbor (B). This is inferred from transitions where the before state had C=0, leading to changes in B and C. The rule applies only when the clicked cell is 0, as all observed examples show this condition. Other cases (e.g., clicked cell=1) are not covered here due to insufficient data.

## P04-018

When the action E (glyph g3) is clicked and the clicked cell is 1, it flips itself and its left neighbor (D). This is determined by observing that in all transitions, clicking E (which was 1) caused E to change from 1 to 0 and D to change from 0 to 1, indicating a flip of the clicked cell and its left neighbor when the clicked cell is 1. Counterexamples where E=0 triggered similar flips are not contradictions, as the rule explicitly requires the clicked cell to be 1 for the effect to occur. Unobserved cases where E=0 remain open, as the rule does not address them.

## P04-019

When the g3 glyph (button E) is clicked, flip the clicked cell and its left neighbor (D) regardless of the clicked cell's value. This is supported by both positive examples (where E was 0) and counterexamples (where E was 1), as all instances show D and E flipping. The original condition specifying E=0 is contradicted by counterexamples where E=1 still triggered the same effect, indicating the rule applies universally to g3 clicks.

## P04-020

Clicking button D (glyph g1) toggles its own value from 0 to 1 or 1 to 0. The condition is that the cell is clicked, and the effect is to flip its value, as evidenced by all transitions showing D's state changing from 0 to 1 when clicked, with no neighbor modifications observed in the effect.

## P04-021

When the action is F (glyph g2), the clicked cell (F) is flipped. This applies regardless of the clicked cell's initial value, as all observed transitions show that clicking F toggles its own state (from 0 to 1 or 1 to 0) without affecting any neighbors. The condition is always met since the effect is consistent across all examples, and no other cells are modified in the next state.

## P04-022

When the action is G (glyph g1) and the clicked cell is 0, clicking it toggles the cell to 1, leaving all other cells unchanged. This rule applies based on the observed transitions where the before state consistently has G as 0, and the effect is a direct flip of the clicked cell's value.

## P04-023

Clicking a g2 button (like H) when it is 0 flips it to 1 and flips the right neighbor (I) from 1 to 0. This rule applies when the clicked cell is 0 and the right neighbor is 1, as observed in all transitions where H was 0 and I was 1 before the action.

## P04-024

When the action is H (glyph g2), flip the clicked cell (H) and its right neighbor (I), regardless of the clicked cell's value. This rule reconciles the single positive example (where H was 0) with counterexamples (where H was 1 but flips still occurred), as the effect depends solely on the action, not the clicked cell's state. The original condition requiring H to be 0 is contradicted by counterexamples where H=1 yet flips occurred, necessitating removal of the value-dependent condition.

## P04-025

When the action is I (glyph g1), flip the clicked cell regardless of its value (0→1 or 1→0) and leave all other cells unchanged. This rule reconciles the in_bucket examples (0→1) and cross_feedback counterexamples (1→0), as both cases involve flipping the clicked cell. The initial hypothesis omitted the 1→0 scenario, but the counterexamples confirm that flipping applies universally for glyph g1.
