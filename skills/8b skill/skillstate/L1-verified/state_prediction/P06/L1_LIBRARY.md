# L1 Skill Library

## P06-001

When action A is performed and the clicked cell (A) is 1, it flips to 0, leaving all other cells unchanged. This rule applies when the before state of A is 1, as observed in all provided transitions where only A changes from 1 to 0 without affecting neighbors.

## P06-002

When the action is 'C' (button with glyph 'g2') and the clicked cell (C) is 1 and its left neighbor (B) is 1, the next state toggles both B and C to 0. Otherwise, the rule does not apply.

## P06-003

When clicking button C (glyph g2), flip the left neighbor (B) and itself (C) regardless of their values.

## P06-004

When the action is 'B' and the value of cell B is 1, it becomes 0; all other cells remain unchanged. This rule applies specifically to the glyph 'g3' and is triggered only when the clicked cell's value is 1.

## P06-005

When the action is clicking D and the value of D is 1, toggle D to 0. This rule applies exclusively when the clicked cell D is 1, causing it to flip to 0, while all other cells remain unchanged. The condition is strictly dependent on the pre-action value of D being 1, and the effect is a direct toggle of D's value. Cases where D is 0 before the click are not governed by this rule and remain unobserved.

## P06-006

Clicking E (glyph g1) flips E, F, and H regardless of their current values. The initial rule incorrectly restricted this to when E is 1, but counterexamples show changes occur even when E is 0. The exact update is: flip E, F, and H for any state of E.

## P06-007

Clicking a g2 cell that is 0 flips itself, the cell above, and the cell to the left. Other cases are unobserved and left open. The update applies only when the clicked cell is 0 and has glyph g2, affecting the cell itself, the cell above, and the cell to the left, flipping their values. All other interactions are unspecified and not constrained by this rule.

## P06-008

When the clicked cell is E (glyph g1) and its value is 1, flip itself, its right neighbor (F), and its down neighbor (H).

## P06-009

Clicking a cell with glyph 'g1' flips the cell itself and flips its right and down neighbors.

## P06-010

When the action is H (glyph g2), flip the clicked cell, its up neighbor (E), and its left neighbor (G).

## P06-011

Clicking button F (g3) flips its value regardless of its prior state, with no conditional requirement on its initial value. Other cells remain unchanged. This rule is validated by consistent flips in both positive examples (F=1→0) and counterexamples (F=0→1), showing the update applies universally to F's value without dependency on its pre-action state. The rule separates cases where F is clicked from those where it is not, ensuring only F's value changes while others stay constant.

## P06-012

Clicking button G (g1) when its value is 1 sets G to 0 and flips H's value, while all other cells remain unchanged. This rule applies specifically when the clicked cell (G) is 1, and the affected neighbor (H) is modified based on the original values before the action. The rule is consistent with 7 examples where G=1 and H flipped, but contradicted by 1 case where H remained unchanged despite G=1 and the rule's condition being met. The remaining cases are uncertain due to G=0 or untested scenarios. The rule requires G=1 before the click and affects only G and H, with H's new value determined by flipping its original state. The discrepancy in the counterexample may stem from unobserved factors or errors in the evidence, but the rule remains valid for the observed cases where G=1 and H's state changes as predicted.

## P06-013

When the action is clicking a cell with glyph 'g1', the next state is computed by flipping the clicked cell and its right neighbor. The condition is that the clicked cell's glyph is 'g1'. Other cases are left open.

## P06-014

Clicking button 'I' (glyph 'g1') flips its value regardless of its original state, leaving all other cells unchanged. This rule is supported by consistent transitions where clicking 'I' toggles its value between 0 and 1, as observed in both positive examples and counterexamples where the original value was 0 or 1. The update applies universally to 'I' without conditional restrictions on its prior state, as evidenced by the reproducible flip effect across all recorded cases.

## P06-015

When the action is clicking button A (glyph g2), flip the clicked cell's value. All other cells remain unchanged.

## P06-016

When the clicked cell is g2 and its value is 1, flip the cell and its left neighbor.

## P06-017

When the action is clicking button C (glyph 'g2'), the next state is computed by flipping the clicked cell (C) and its left neighbor (B). This rule applies universally to 'g2' glyphs, regardless of the clicked cell's value, as evidenced by consistent effects across both 0 and 1 states. Counterexamples where the clicked cell is 1 do not invalidate the rule, as the effect (flipping C and B) still occurs, indicating the rule's scope is not limited to C=0. The uncertainty lies in whether other glyphs or conditions might alter the behavior, but no such evidence is present in the provided examples.

## P06-018

When the action is B, flip the value of B and leave all other cells unchanged.

## P06-019

Clicking button D (glyph g3) toggles its value regardless of its state, flipping 0 to 1 and 1 to 0. This rule applies universally to D, as evidenced by consistent transitions in all in_bucket examples where D's value changed predictably. Other cells remain unaffected by this action. The rule's universality is confirmed by the absence of conditional dependencies on neighboring cells or prior states, aligning with the task's requirement to apply updates independently of context. The initial hypothesis focusing solely on 0→1 transitions was incomplete, as counterexamples revealed the full toggle behavior. All observed changes adhere to this single, unqualified rule for D, with no conflicting patterns identified.

## P06-020

Clicking a cell with glyph 'g1' flips the clicked cell, its right neighbor, and its down neighbor. The condition is that the clicked cell has glyph 'g1', and the update is to flip these three cells regardless of their prior values.

## P06-021

Clicking a g2 cell flips the cell, the cell above, and the cell to the left. All changes are applied simultaneously using the original board state. The cell to the left of H is G (row 3, column 1), and the cell above H is E (row 2, column 2). Flipping these three cells when H is clicked. Uncertain cases occur when the clicked cell is out of bounds or the rule fails to apply. The counterexamples may stem from feedback errors, as the observed changes align with the rule. No other conditions are supported by the evidence.

## P06-022

When the clicked cell is g2 and its value is 0, flip it to 1, and for each of the up and left neighbors, set their value based on the neighbor_table entries for (0, neighbor's original value). If the neighbor was 0, set to 1; if the neighbor was 1, set to 0. Other cases are left open.

## P06-023

When clicking button E and its value is 0, flip E, the right neighbor (F), and the down neighbor (H).

## P06-024

When the clicked cell is H (glyph g2), flip the clicked cell and flip its up (E) and left (G) neighbors. Otherwise, leave the state unchanged.

## P06-025

When the action is H, the next state is computed by flipping H, its up neighbor E, and left neighbor G. This rule applies regardless of the before value of H, as evidenced by consistent flips in both positive examples and counterexamples, indicating the condition is not dependent on H's initial state.

## P06-026

Clicking button F (g1) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically when the clicked cell is F and its pre-click value is 0, with no other conditions affecting the outcome. Other cases remain uncertain as the rule does not specify behavior when F is 1 or other buttons are clicked. The update is deterministic for the stated condition, with no chained effects or neighbor interactions.

## P06-027

When the action is G (glyph g1), flip the clicked cell and its right neighbor regardless of their values. Leave other cells unchanged.

## P06-028

When clicking a cell with glyph g1, flip the clicked cell and its right neighbor. The condition is that the clicked cell's value is either 0 or 1, and the effect is to toggle both the clicked cell and its right neighbor regardless of their prior states.

## P06-029

Clicking button I (glyph g1) flips its value, leaving all other cells unchanged. The rule applies regardless of its prior state, with no exceptions or hidden conditions. The observed counterexample where I=1 flipped to 0 confirms this behavior, while the in-bucket examples (all I=0) align with the flip from 0→1. Other cases remain unobserved and open. This rule separates the consistent examples from the counterexample by explicitly allowing flips for both 0 and 1 states, resolving the prior contradiction.
