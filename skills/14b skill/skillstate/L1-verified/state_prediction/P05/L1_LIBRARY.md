# L1 Skill Library

## P05-001

When the action 'A' (glyph g2) is performed, if the clicked cell's value is 1, it flips to 0, and all other cells remain unchanged. This is evident from transitions where the first bit (A) changes from 1 to 0 while the rest of the state remains identical, confirming no neighbor effects. The condition is testable by verifying the clicked cell's value before the action. Cross-feedback cases where the clicked cell was 0 do not contradict this rule, as the skill's claim applies only when the clicked cell is 1. Unobserved cases where the clicked cell is 1 but neighbors are affected remain open, but no evidence contradicts the current rule.

## P05-002

When a cell with glyph g1 is clicked, flip the clicked cell and the cell directly below it, regardless of the clicked cell's value. The observed effect in the positive example and counterexamples show that the rule applies whenever a g1 cell is clicked, irrespective of whether its value is 0 or 1. The initial hypothesis incorrectly required the clicked cell to be 1, but counterexamples demonstrate the effect occurs even when the clicked cell is 0, confirming the value is irrelevant to the rule's activation.

## P05-003

When button B (glyph g1) is clicked, it flips itself and the cell at position E (row 2, column 2), regardless of B's value. The original hypothesis that this rule applied only when B was 1 is contradicted by counterexamples where B was 0 but the same flip occurred. The revised rule holds for all transitions involving B, as evidenced by both the consistent in_bucket examples (where B was 1) and the counterexamples (where B was 0). Further data would clarify if exceptions exist, but current evidence supports this unconditional behavior.

## P05-004

Clicking button C (glyph g2) flips the clicked cell regardless of its previous value. All observed transitions show the clicked cell changes state (0 to 1 or 1 to 0), and the effect only modifies this cell, leaving others unchanged. The rule applies in all cases, as both positive examples (where the cell was 1) and counterexamples (where the cell was 0) demonstrate flipping the clicked cell. The initial hypothesis restricting the rule to when the cell was 1 is refuted by counterexamples where the cell was 0 but still flipped.

## P05-005

When the action is clicking button D (glyph g3), if the clicked cell's value is 1, flip the clicked cell (D) and its right neighbor (E). This is inferred from transitions where D was 1 before the click, resulting in both D and E being flipped to 0. Since all observed examples have D as 1 before the action, the condition is tentative as no cases with D=0 are present to confirm the rule's full applicability.

## P05-006

Clicking button D (glyph g3) toggles itself and its right neighbor (E) regardless of the clicked cell's initial value. This is supported by both cases where D=1 (in_bucket examples) and D=0 (cross_feedback counterexamples) resulted in D and E toggling. The original condition requiring D=1 is invalid, as counterexamples show toggling occurs even when D=0. The update consistently affects D and E with no dependency on the clicked cell's state.

## P05-007

When a button with glyph g3 is clicked, flip the clicked cell and its right neighbor. This is supported by both in_bucket examples (where E was 1) and counterexamples (where E was 0), as all cases resulted in flipping E and F. The condition depends solely on the glyph, not the clicked cell's value, as the effect remains consistent regardless of whether the clicked cell was 0 or 1. This rule explains all observed transitions without requiring additional exceptions.

## P05-008

The correct condition is that clicking E (glyph g3) always flips the clicked cell (E) and its right neighbor (F), regardless of E's original value. The initial hypothesis incorrectly assumed E must be 1, but the counterexample shows that even when E=0, the action flips E and F. This indicates the rule applies universally to E's clicks, not just when E is 1. The in_bucket examples coincidentally had E=1, but the cross_feedback counterexample confirms the rule's validity across all E states.

## P05-009

When the action is F (glyph g1), flipping the clicked cell (F) and the cell directly below it (I) occurs regardless of the clicked cell's value. This is supported by both positive examples (where F was 1) and counterexamples (where F was 0), showing the effect consistently applies to F and I without dependency on the clicked cell's state. The original condition requiring the clicked cell to be 1 is invalidated by counterexamples where the effect occurred despite F being 0. The rule applies universally to F and I, with no exceptions observed in the data.

## P05-010

When action F (glyph g1) is clicked, flip the clicked cell and the cell directly below (I), regardless of the clicked cell's value. This is supported by the positive examples where F=1 led to F flipping to 0 and I flipping to 1, and counterexamples where F=0 resulted in F flipping to 1 and I flipping to 0 or 1, depending on its original state. The condition is not dependent on the clicked cell's value, as both scenarios consistently trigger the same effect of flipping the clicked cell and its downward neighbor.

## P05-011

When the action 'G' is performed on a cell with glyph 'g2', it flips its state (0 to 1 or 1 to 0) regardless of its initial value. This is supported by 10 consistent transitions where clicking 'G' on '1' flipped it to '0', and the counterexample shows that clicking 'G' on '0' flipped it to '1'. The rule applies only to the clicked cell, leaving others unchanged. The earlier claim restricting flips to '1' was incorrect; the correct condition is that any state of the clicked cell triggers a flip.

## P05-012

When the action 'H' is performed, if the clicked cell (H) is 1, it flips to 0. This is determined by examining the before and next_state in transitions, where H's value changes from 1 to 0 in all provided examples, with no effect on neighboring cells as the stencil is self. The condition is that the clicked cell is 1, and the rule applies independently of other properties, leaving unchanged cells unaffected.

## P05-013

When a cell with glyph g3 is clicked, if its value is 1, it flips to 0. The condition is that the clicked cell is 1, and the next state is computed by flipping the clicked cell's value while leaving all other cells unchanged. This rule applies to the observed transitions where the clicked cell (I) was 1, and the effect only modified the clicked cell. The stencil is 'self', indicating no neighboring cells are affected. Other cases (e.g., when the clicked cell is 0) are not confirmed by the provided data and remain tentative.

## P05-014

When clicking button A (glyph g2), if the clicked cell is 0, it flips to 1. The effect only changes the clicked cell's value, leaving all others unchanged. This rule applies when the before state has the clicked cell as 0, as evidenced by the transitions where the first character (cell A) changes from 0 to 1 in next_state. Other cases, such as when the clicked cell is 1, are not covered by the provided examples and remain tentative.

## P05-015

Clicking button B (glyph g1) when its value is 0 flips the clicked cell to 1 and the cell directly below it (E) to the opposite of its original value. This rule applies only when the clicked cell is 0, affecting only the clicked cell and its down neighbor, with the neighbor's value flipping based on its original state. All counterexamples involve the clicked cell being 1, violating the required condition.

## P05-016

When a g1 button is clicked and its value is 0, flip the clicked cell and the cell directly below it (down). This rule applies if the clicked cell is 0, affecting the clicked cell and its downward neighbor, with all changes computed simultaneously from the original state.

## P05-017

Clicking button C (glyph g2) flips its own value from 0 to 1 or 1 to 0, with no effect on neighboring cells. The condition is that the action is applied to a cell with glyph g2, and the effect is determined solely by the clicked cell's original value, flipping it without considering neighbors or other properties.

## P05-018

When the action is clicking a cell with glyph g3 and the clicked cell's value is 0, the clicked cell and its right neighbor are flipped. This rule is tentative based on the single observed transition where clicking D (g3) at 0 changed D to 1 and E to 0, with no other cells affected.

## P05-019

The rule for action D (glyph g3) is that clicking it always flips the clicked cell (D) and its right neighbor (E), regardless of the clicked cell's value. The original hypothesis incorrectly restricted this to cases where the clicked cell was 0, but counterexamples show the flip occurs even when D is 1. The correct condition is that clicking D (glyph g3) triggers a simultaneous flip of D and E, irrespective of their pre-click values. This explains both the consistent in_bucket examples (where D was 0) and the counterexamples (where D was 1). The rule applies universally for glyph g3 on D, with no exceptions observed in the data.

## P05-020

When clicking button E (glyph g3), if the clicked cell is 0, flip it to 1 and flip its right neighbor (F) to 0. This applies to transitions where the before state has E as 0, and the next state updates E to 1 and F to 0 while leaving other cells unchanged.

## P05-021

When clicking a cell with glyph g3 that is in state 0, flip the cell and its right neighbor. This rule applies if the clicked cell is 0, as observed in the transition from before state 000000001 to next_state 000011001, where clicking E (position 4) caused positions 4 (E) and 5 (F) to flip from 0 to 1. The condition is testable by checking the clicked cell's state before the action, and the effect is computed by flipping the clicked cell and its right neighbor using the neighbor_table for (0,0) → 1. This rule is tentative due to limited examples.

## P05-022

Clicking button F (glyph g1) toggles itself and the cell directly below (I) regardless of F's state. The condition is that the action is performed on F, and the effect is to flip F and I. This rule applies to all examples where F is clicked, whether F was 0 or 1, as counterexamples show toggling occurs even when F=1, contradicting the initial condition of F=0. The observed effect consistently flips both F and I, with no dependency on their pre-action values beyond the action itself.

## P05-023

When the action is F (glyph g1), flip F and the cell at position I (row 3, column 3) regardless of the clicked cell's value. This is supported by positive examples where F was 0 and counterexamples where F was 1, though the latter lack explicit data. The original rule requiring F=0 is contradicted by counterexamples, confirming the condition is independent of F's state. The update applies to all cases, flipping F and I simultaneously using their original values. The uncertain cross_feedback case highlights missing F=1 data, leaving those scenarios unverified but consistent with the rule.

## P05-024

Clicking button G (glyph g2) toggles its state (0 to 1 or 1 to 0) regardless of its initial value, with no effect on neighboring cells. This is supported by all transitions where G's state changes (both 0→1 and 1→0) while other cells remain unchanged, indicating a self-only effect contingent solely on the clicked cell's initial value, irrespective of whether it is 0 or 1.

## P05-025

Clicking button H (glyph g1) toggles its value from 0 to 1 when it is 0 in the before state, with no effect on neighbors. This condition is supported by in_bucket examples where H=0 before the click and H=1 afterward. Counterexamples, such as when H=0 but remains 0 or H=1 flips to 0, indicate exceptions not explained by the rule. The condition remains valid for cases where H=0, but unobserved scenarios (e.g., H=1) are left open.

## P05-026

Clicking a g3 button (like I) toggles the clicked cell between 0 and 1, regardless of its initial state, with no effect on neighbors. The condition is that the clicked cell is either 0 or 1, and the next state is the original state with the clicked cell flipped. This reconciles the in_bucket examples (0→1) with cross_feedback counterexamples (1→0), showing the rule applies universally to g3 buttons.
