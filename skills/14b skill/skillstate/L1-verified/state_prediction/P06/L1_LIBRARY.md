# L1 Skill Library

## P06-001

When the action is A (glyph g2), if the clicked cell (A) is 1, it flips to 0. This is observed in all provided transitions where the before state has A as 1, resulting in the next_state with A as 0. The effect only changes cell A, indicating no neighbors are affected. Since all examples have A as 1 before the click, the rule is tentative and may not cover cases where A is 0, which are not represented in the data.

## P06-002

The action on C (glyph g2) flips the clicked cell and its left neighbor (B) regardless of the clicked cell's value. This is supported by both positive examples (where C was 1) and counterexamples (where C was 0), showing the effect occurs consistently. The original condition of requiring C to be 1 was contradicted by counterexamples where C was 0 but the same flip occurred. Thus, the rule applies universally to g2 buttons, flipping the cell and its left neighbor irrespective of the clicked cell's state.

## P06-003

When clicking a g2 button (like C), flip the clicked cell and its left neighbor (B), regardless of the clicked cell's value. This is supported by both the in_bucket examples (where C was 0) and cross_feedback counterexamples (where C was 1), which consistently show B and C flipping. The original condition requiring the clicked cell to be 0 is contradicted by counterexamples where C was 1 but the same effect occurred. The rule applies universally to g2 buttons, as the effect depends only on the glyph, not the clicked cell's value, aligning with the public task guide's note that same-glyph transitions may vary based on cell values but here show consistent behavior.

## P06-004

The rule for clicking button B (glyph g3) must be revised. The original claim that clicking B flips it from 1→0 but leaves 0 unchanged is contradicted by counterexamples where B=0 flipped to 1. The correct condition is that clicking B toggles its value (0↔1), regardless of its initial state. This explains both the in_bucket cases (B=1→0) and counterexamples (B=0→1). The inconsistency arises from the original rule omitting the 0→1 case, which is now confirmed by evidence. The revised rule applies universally to B's value, ensuring all transitions are captured without exceptions.

## P06-005

When a g3 button is clicked and its value is 1, flip it to 0. The rule applies only to the clicked cell (self stencil), as all observed transitions show the clicked cell (D) changing from 1 to 0 with no other cells affected. The condition is that the clicked cell is 1, and the effect is a flip to 0, with no neighboring cells modified. This rule is tentative due to limited examples where the clicked cell was 1, and other cases (e.g., clicked cell 0) remain untested.

## P06-006

The rule for clicking a g1 button (like E) is to flip the clicked cell and its right (F) and down (H) neighbors regardless of the clicked cell's value. This conclusion arises from the in_bucket examples where clicking E with a 1 value triggered the flip, and the cross_feedback counterexamples where clicking E with a 0 value also caused the flip. The original condition requiring the clicked cell to be 1 is invalid, as counterexamples show the effect occurs even when the cell is 0. The correct rule applies unconditionally to g1 buttons, flipping the specified neighbors simultaneously without checking the clicked cell's state.

## P06-007

When the action H (glyph g2) is clicked and the clicked cell is 0, flip the clicked cell and its up and left neighbors. This is determined by observing that clicking H (originally 0) changes itself and its up (E) and left (G) neighbors from 1 to 0, while the clicked cell flips from 0 to 1, consistent with flipping the clicked cell and its up and left neighbors when the clicked cell is 0.

## P06-008

When clicking button E (glyph g1), if the clicked cell is 1, flip it to 0 and simultaneously flip its right neighbor (F) and below neighbor (H). This rule applies to the observed transitions where the before state had E=1, and the effect changed E, F, and H accordingly. Other cases are not confirmed due to limited examples.

## P06-009

When a g1 button is clicked, regardless of its value (0 or 1), the cell itself, the cell to the right, and the cell below it are flipped. This rule applies universally to all g1 clicks, as evidenced by the in_bucket example where the clicked cell was 1 and the effect matched. Counterexamples involving g1 clicks with a 0 value (e.g., '001011000' → '001000010') show the same pattern of flipping, contradicting the initial condition that required the clicked cell to be 1. The revised rule aligns with all observed cases, as the effect depends only on the glyph, not the clicked cell's value.

## P06-010

When the action H (glyph g2) is clicked, flip the clicked cell (H) and its up (E) and left (G) neighbors, regardless of the clicked cell's state. This is confirmed by positive examples where H was 0 and counterexamples where H was 1, both resulting in the same flip of H, E, and G. The initial condition based on H being 0 was incorrect, as the rule applies unconditionally. The revised rule aligns with all observed transitions, including cases where H was 1, showing that the effect depends solely on the action and not the clicked cell's value.

## P06-011

When the action F (glyph g3) is performed, if the clicked cell (F) is 1, it flips to 0. This is observed in all transitions where F was 1 before the click, resulting in F becoming 0 in the next state, with no other cells changing. The condition is that the clicked cell's value is 1, and the effect is a self-flip of the clicked cell.

## P06-012

When clicking button G (glyph g1), flip G and its neighbor H regardless of the clicked cell's value. This is supported by 7 in-bucket examples where G=1 (flipping to 0) and 2 counterexamples where G=0 (flipping to 1), showing consistent behavior. The original rule's condition (G=1) was overly restrictive, but the evidence indicates flipping occurs universally for glyph g1. The update is to flip G and H irrespective of G's state, resolving the contradiction.

## P06-013

When the action is G (glyph g1) and the clicked cell is 1, flip the clicked cell to 0 and flip the right neighbor (H). This applies only if the clicked cell is 1; other cases are not determined by this rule. The rule is supported by the in_bucket example where G=1 and H=0 flipped to 1, and contradicted by counterexamples where G=1 and H=1 flipped to 0, confirming the flip mechanism. Cases where G=0 show no effect, aligning with the rule's condition.

## P06-014

When the action 'I' (glyph g1) is clicked, the cell flips its value (0→1 or 1→0) regardless of its initial state. This is supported by positive examples where initial 1s flipped to 0 and counterexamples where initial 0s flipped to 1. The rule applies unconditionally to glyph g1, with no neighbor effects, as all transitions show only the clicked cell changing. The original hypothesis incorrectly restricted the flip to 1→0, but counterexamples demonstrate that 0→1 flips also occur, confirming a universal toggle behavior for g1.

## P06-015

When the action is clicking button A (glyph g2) and the clicked cell's value is 0, flip it to 1. This rule applies because all observed transitions show that clicking A changes its state from 0 to 1, with no effect on neighboring cells. The condition is testable by checking if the clicked cell (A) is 0 in the before state, and the next state is computed by flipping A's value while leaving all other cells unchanged. This is tentative as there are no examples where A was 1 before the click.

## P06-016

When the action is C (glyph g2), flipping the clicked cell (C) and its left neighbor (B) occurs regardless of the clicked cell's value. This is supported by consistent transitions in in_bucket where C=1 and cross_feedback counterexamples where C=0, both resulting in B and C flipping. The original condition requiring C=1 is invalid, as counterexamples show the effect occurs even when C=0. The rule applies universally to glyph g2, with no observed exceptions. Unobserved cases remain open, but the consistent effect across all examples confirms the update.

## P06-017

When the action 'C' (glyph g2) is clicked and the cell's value is 0, flip the clicked cell (C) and its left neighbor (B). This is inferred from transitions where clicking C (0) consistently changed B and C from 0 to 1, with no variation in other properties affecting the outcome.

## P06-018

When the action is B (glyph g3) and the clicked cell's value is 0, flip it to 1 and leave all other cells unchanged. This rule is supported by three consistent examples where B was 0 before the action and flipped to 1. The counterexample involves B=1 before the action, which falls outside the rule's scope as it only applies when the clicked cell is 0. The observed change in the counterexample does not contradict the rule, as the rule does not address scenarios where the clicked cell is 1. Unobserved cases where B=1 remain open.

## P06-019

Clicking button D (glyph g3) toggles its state (0 to 1 or 1 to 0) regardless of its initial value, leaving all other cells unchanged. The condition is that the clicked cell (D) must be either 0 or 1 in the before state. This is inferred from the transitions where D's value flips in both the in_bucket examples (D=0 to 1) and cross_feedback counterexamples (D=1 to 0), confirming that the rule applies universally to g3 buttons. The original hypothesis was incomplete, as it only considered D=0; the counterexamples demonstrate that the toggle effect occurs regardless of D's initial state.

## P06-020

When the action is E (glyph g1) and the clicked cell is 0, flip the clicked cell (E) and its right (F) and down (H) neighbors. All other cells remain unchanged.

## P06-021

When a g2 button is clicked, flip the clicked cell and its up and left neighbors regardless of the clicked cell's value. The positive examples show this effect when H=1, but counterexamples demonstrate the same flip occurs when H=0, contradicting the original condition that required H=1. This indicates the rule depends solely on the glyph (g2) and action, not the cell's value. The observed transitions confirm that the effect is consistent across all cases where a g2 button is clicked, with no dependency on the pre-click value.

## P06-022

When the action is clicking a 'g2' button (like H) and the clicked cell's value is 0, flip the clicked cell, its up neighbor (row-1, same column), and its left neighbor (same row, column-1). The next state is computed by applying these flips simultaneously using the original board values. This rule applies unconditionally when the clicked cell is 0, but other cases (e.g., clicked cell is 1) are not determined here. The observed example matches this pattern, where clicking H (0) flipped H (self), E (up), and G (left) in the state transition from '001000101' to '001010011'.

## P06-023

When clicking button E (glyph g1), flip E, F, and H regardless of the clicked cell's value. This is inferred from both cases where E was 0 (consistent with original rule) and counterexamples where E was 1 but the same flip occurred. The original condition requiring E=0 is contradicted by counterexamples, necessitating an unconditional rule. However, the exact mechanism for E=1 cases remains unobserved, leaving their validity open.

## P06-024

When action H (glyph g2) is clicked, flip the clicked cell (H), its up neighbor (E), and its left neighbor (G), regardless of the clicked cell's value. The next state is computed by toggling these three cells' values (0→1 or 1→0) while leaving all other cells unchanged. This condition aligns with the in_bucket example where H was 1 and the effect applied, and contradicts cross_feedback cases where H was 0 but the effect still occurred, indicating the rule does not depend on the clicked cell's value.

## P06-025

Clicking a 'g2' button (H) flips the clicked cell and its up and left neighbors regardless of its value. The condition is not based on the clicked cell's value but on the glyph's predefined stencil. The original rule incorrectly assumed H=0 as a condition, but counterexamples show the effect occurs when H=1, indicating the rule applies universally for 'g2' glyphs. This contradicts the initial hypothesis but aligns with the observed behavior in both positive and counterexamples, suggesting the condition is independent of the clicked cell's state.

## P06-026

When the g3 button F is clicked, if the clicked cell is 0, it flips to 1. This rule applies to all transitions where F is clicked, as evidenced by the consistent change from 0 to 1 in position 5 (F) across all provided before and next_state pairs, with no other cells affected. The condition is that the clicked cell (F) is 0, and the effect is to flip it to 1, with no neighbor changes due to the self stencil. Counterexamples involve F being 1, which do not contradict the rule since the condition (cell is 0) was unmet. The rule remains valid for the observed cases where the clicked cell was 0.

## P06-027

Clicking a g1 button (like G) flips the clicked cell and its right neighbor. The condition is the clicked cell's glyph is g1, and the effect is to flip both the clicked cell and its right neighbor, regardless of their original values. This rule applies when the action is performed on a g1 button, and the changes are computed by toggling the clicked cell and its immediate right neighbor in the grid.

## P06-028

Clicking button G (glyph g1) when the clicked cell is 0 flips the clicked cell (G) to 1 and the right neighbor (H) to 1. This rule applies only when the clicked cell is 0, as all observed transitions show G starting as 0. The effect is computed by setting G to 1 and H to 1 regardless of H's original value, with no changes to other cells.

## P06-029

Clicking a button with glyph g1 when its value is 0 flips it to 1, with no changes to neighboring cells. This applies when the clicked cell is 0, as all observed transitions show the clicked cell (I) changing from 0 to 1 while other cells remain unchanged. The rule is specific to glyph g1 and the condition that the clicked cell is 0, as no neighboring cells are affected in any of the provided examples.
