# L1 Skill Library

## P08-001

When the g3 glyph (button A) is clicked and its value is 1, flip the clicked cell (A) and its right neighbor (B) to 0. This applies to all transitions where the before state has A=1, as observed in the provided examples. The rule is unconditional on other properties, and the changes are limited to positions 0 (A) and 1 (B) in the state string.

## P08-002

Clicking button A (glyph g3) flips its value from 1 to 0 when it is 1, leaving all other cells unchanged. The rule applies only when the clicked cell is 1, as all observed transitions show the first cell (A) changing from 1 to 0 while others remain the same. No other cells are affected, indicating a self-stencil update rule for glyph g3 under this condition.

## P08-003

The rule applies when clicking a 'g1' cell (e.g., B) with a value of 1. It flips the clicked cell and the cell directly below (e.g., B and E) only if the neighbor's original value matches specific conditions (not fully specified). This explains the positive example (B=1 flipping B and E). However, when the clicked cell is 0 (as in the counterexample), the rule does not trigger, leading to uncertainty because the skill lacks conditions for clicked=0. The exact update for the positive case is flipping B and E when B=1, but outcomes for B=0 remain unobserved and unexplained by the current rule.

## P08-004

Clicking a g1 button (like B) when its value is 1 flips it to 0, with no effect on neighbors. The condition is the clicked cell's value being 1, and the update applies only to the clicked cell itself, leaving others unchanged.

## P08-005

When the action is C (glyph g2), flip the clicked cell's value regardless of whether it is 0 or 1. The next state is computed by toggling C's value (0→1 or 1→0), leaving all other cells unchanged. This rule applies to all observed cases, including the counterexample where C was 0 before the action and flipped to 1. The original hypothesis was incomplete, as it only considered C=1, but the counterexample confirms that the rule applies universally to glyph g2 actions on cell C.

## P08-006

When the action is clicking a g2 button (like D), the condition is that the clicked cell is flipped regardless of its initial value. The rule flips the clicked cell (0→1 or 1→0) and leaves all other cells unchanged. This is supported by the in_bucket examples where clicking D toggled its value, and the counterexample where D was 0 and flipped to 1, confirming the flip applies universally to g2 buttons. The initial claim about requiring the cell to be 1 was incorrect and contradicted by the counterexample.

## P08-007

Clicking button E (glyph g1) when it is 1 flips the clicked cell (E) and the cell directly below it (H). The condition is that the clicked cell (E) is 1, and the effect is to flip both E and H, regardless of their original values. The in_bucket examples confirm this rule, while cross_feedback counterexamples either violate the condition (E≠1) or show H not flipping when E=1, which may indicate exceptions or errors in the counterexamples. The rule remains valid for cases where E=1 and H flips as observed in positive examples.

## P08-008

When the action is E (glyph g1), if the clicked cell is 1, it flips to 0 and no neighboring cells are affected. The rule applies only when the clicked cell's value is 1, as all observed transitions show the cell changing from 1 to 0 with no changes to other cells. The condition is testable by checking the clicked cell's value before the action.

## P08-009

The action F (glyph g3) flips the clicked cell regardless of its value. In_bucket examples show F=1 flipping to 0, while cross_feedback counterexamples reveal F=0 flipping to 1, confirming that the rule applies universally. The initial claim was incomplete, but the consistent flip behavior across all observed cases (both 0→1 and 1→0) establishes that F always toggles the cell’s value when clicked.

## P08-010

When the action is G (glyph g2), the clicked cell flips its value (0 to 1 or 1 to 0). No other cells are affected. This rule is supported by consistent transitions in in_bucket examples where G was 1 before flipping to 0, but contradicted by a counterexample where G was 0 before and flipped to 1. The original skill omitted the 0→1 case, leaving it uncertain whether flipping applies to both 0 and 1. The counterexample confirms that the rule must account for both states, though no examples with G=0 were initially observed.

## P08-011

Clicking a g3 button (like H) when it is 1 flips the clicked cell and its right neighbor (I) from 1 to 0. The condition is that the clicked cell is 1, and the effect applies only to the clicked cell and its immediate right neighbor, leaving all other cells unchanged.

## P08-012

Clicking H (glyph g3) flips its own value from 1 to 0 when it is 1 in the before state, and also flips the right neighbor (I) if that neighbor is 1. This explains why in some transitions only H changes (when I is 0) and in others both H and I change (when I is 1). The condition is testable by checking if the clicked cell (H, position 8) is 1 and whether the right neighbor (I, position 9) is 1 in the before state. The effect is to set H to 0 and, if I is 1, set I to 0. This reconciles the in_bucket examples (where I was 0) with counterexamples (where I was 1). Other cases remain unobserved.

## P08-013

Clicking a g1 button (like I) flips its own state from 1 to 0 if it is 1, with no effect on neighboring cells. The condition is that the clicked cell is 1, and the update applies only to the clicked cell itself, leaving all other cells unchanged.

## P08-014

Clicking button A (glyph g3) flips the clicked cell (A) regardless of its value, and flips its right neighbor (B) only if B is 1. The rule applies universally to A, but B is affected conditionally based on its pre-click value. Positive examples confirm this when B=1 (both A and B flip), while counterexamples show A flips even when B=0, validating the distinction between unconditional and conditional effects.

## P08-015

Clicking a cell with glyph g3 (like button A) flips the clicked cell from 0 to 1 when the clicked cell is 0, leaving all other cells unchanged. This is based on transitions where the clicked cell was 0, and no neighbor changes were observed, indicating a self-only stencil. The rule is tentative for cases where the clicked cell is 1, as no such examples are provided.

## P08-016

When the action is on a button with glyph g1, the clicked cell and the cell directly below it are flipped. This applies regardless of the clicked cell's original value, as observed in transitions where clicking B (g1) toggles itself (index 1) and the cell below it (index 4, E). The rule is unconditional on the before state's values, as all provided examples show this consistent effect.

## P08-017

Clicking button B (glyph g1) flips its own value from 0 to 1 when it is 0 in the before state, but also flips the cell directly below (E) if E is 0. This reconciles the positive examples where E remains unchanged (E=1) with counterexamples where E=0 and flips to 1, confirming a down stencil and neighbor-dependent updates.

## P08-018

Clicking button C (glyph g2) when its value is 0 flips it to 1 and leaves all other cells unchanged. The condition is that the clicked cell (position 2) is 0, and the effect is a self-only update flipping the cell to 1, with no neighbor modifications observed in the transitions.

## P08-019

When action D is performed, the clicked cell (D) flips its value regardless of whether it was 0 or 1. This is supported by both in_bucket examples (where D was 0 and flipped to 1) and cross_feedback counterexamples (where D was 1 and flipped to 0). The original claim that D remains unchanged when 1 was incorrect; the consistent behavior is a flip in all cases. The rule applies solely to the clicked cell, with no effect on neighbors, as no other changes are observed in the states.

## P08-020

When the action is E (glyph g1), if the clicked cell (E) is 0, flip the clicked cell (E) and its right neighbor (H). This is inferred from transitions where E was 0 before the click, resulting in both E and H flipping from 0 to 1, while other cells remain unchanged. The condition is testable by checking the value of E in the 'before' state.

## P08-021

When the action is E (glyph g1), if the clicked cell is 0, it flips to 1 and no other cells change. This is confirmed by the in_bucket examples where E was 0 before and became 1, with no other state differences. Counterexamples show cases where the clicked cell was 1 (violating the 0 condition) or other cells changed despite the clicked cell being 0, contradicting the rule. The rule applies only when the clicked cell is 0, ensuring no neighbor changes, as observed in consistent transitions.

## P08-022

When clicking button F (glyph g3) and the clicked cell is 0, flip it to 1. This rule applies unconditionally to all instances where F is 0, as observed in transitions where only the clicked cell changes from 0 to 1 with no neighbor effects. Counterexamples involve F=1, where the rule does not apply, confirming the condition depends solely on the clicked cell's pre-action value.

## P08-023

When the action is G (glyph g2), if the clicked cell's value is 0, flip it to 1. This rule applies only when the clicked cell is 0, as all positive examples show 0→1 transitions. Counterexamples involve the clicked cell being 1, where the rule does not apply, leaving the behavior for 1→? transitions unobserved. The effect is limited to the clicked cell (self stencil), with no neighbor changes. The rule is consistent with observed 0→1 flips but does not address cases where the clicked cell is 1.

## P08-024

When a g3 button is clicked and its value is 0, flip itself and the cell to its right (neighbor I). This applies to the observed transitions where clicking H (g3) changes its own state from 0 to 1 and flips the right neighbor (I) from 1 to 0, with all other cells unchanged.

## P08-025

The rule for action H (glyph g3) flips the clicked cell regardless of its value (0 or 1), but neighbor changes depend on glyph-specific rules not fully specified. Positive examples show H=0 flipping to 1 without other changes, while counterexamples reveal H=1 flipping to 0 and unintended neighbor alterations (e.g., I). The condition must involve both the clicked cell's value and glyph-specific neighbor updates, but without the rule table, the exact mechanism for neighbor changes remains uncertain. The 'no other changes' claim is contradicted in some cases, suggesting glyph-dependent neighbor effects that are not fully defined.

## P08-026

When clicking button I (glyph g1), if the clicked cell is 0, flip it to 1. The rule applies only when the clicked cell is 0, toggling it to 1 while leaving all other cells unchanged. Counterexamples where the clicked cell was 1 do not contradict this rule, as the condition explicitly restricts application to 0 values. The observed changes in positive examples align with this, whereas changes in counterexamples involve 1s, which fall outside the rule's scope and thus do not invalidate it.
