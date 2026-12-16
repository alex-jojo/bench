# L1 Skill Library

## P02-001

When the action is clicking button A (glyph g1) and its value is 1, the next state of A becomes 0 and the next state of D becomes 1 - D's original value. All other cells remain unchanged. If the value is 0, the effect is undefined and may vary based on other unstated rules.

## P02-002

Clicking button A (glyph g1) flips its value and, if it was 1 before the click, toggles its down neighbor D. This rule applies only when the clicked cell is 1, ensuring D's state depends on the original values of A and D. If A was 0, only A flips without affecting D.

## P02-003

When the action is 'B' and the value of cell B is 1 before the click, flipping cell B from 1 to 0 and flipping cell C regardless of its original value. This rule applies specifically to the glyph 'g3' and is conditional on the clicked cell's initial state being 1.

## P02-004

When clicking a button with glyph g3, the clicked cell and its right neighbor are flipped if the clicked cell's value is 1. Otherwise, only the clicked cell is flipped. This rule applies to all buttons with glyph g3 (B, G, I) and ensures that flipping behavior depends on the clicked cell's initial state, as demonstrated by consistent outcomes in positive examples and counterexamples where the value condition was not met.

## P02-005

Clicking button C (g2) flips its value regardless of its previous state, affecting only the clicked cell. This rule applies when the glyph is g2, and the update is a direct flip of the clicked cell's value without conditions on its prior state.

## P02-006

When button D is clicked, if its value is 1, it becomes 0; otherwise, it remains unchanged. All other cells remain the same.

## P02-007

Clicking button E (glyph g2) toggles its value regardless of its prior state, and leaves all other cells unchanged.

## P02-008

Clicking button F (g1) flips the cell itself (F) and toggles the cell directly below it (I) only if F was 1. The exact update for the full result is: F becomes 1 - F's original value. If F was 1, I becomes 1 - I's original value; otherwise, I remains unchanged. All other cells remain unchanged. This rule separates the positive examples from the counterexamples by explicitly defining that I is toggled only when F was 1, ensuring consistency with both groups of evidence.

## P02-009

When the action is F and the clicked cell (F) is 1, flip the clicked cell (F) and the cell I (position 8).

## P02-010

When the action is G, flip the cell G. If the original value of G was 1, also flip the cell H. This rule applies specifically to the glyph g3, as G has this glyph, and it consistently affects G and H in all observed transitions where G was 1. The rule is validated by in_bucket examples where G was 1 and H flipped, while cross_feedback examples where G was 0 show H remains unchanged, confirming the conditional flip of H based on G's original state.

## P02-011

When the button G is clicked and its value is 1, flip G and flip its right neighbor H. This rule applies when the clicked cell is 1 and the glyph is g3, causing the clicked cell to toggle and the right neighbor to toggle based on the original values.

## P02-012

When the action is H, clicking it toggles its value. This rule applies regardless of the current state of H, as observed in all transitions where H changed from 0 to 1 or 1 to 0. If H is 0 before the click, it becomes 1; if 1, it becomes 0. All other cells remain unchanged. This update separates the group where H changes from the group where it does not, as demonstrated by both consistent examples and counterexamples.

## P02-013

Clicking button I (position 9) toggles its value regardless of its prior state, while leaving all other cells unchanged. This rule is supported by consistent transitions in in_bucket examples where I flips from 0→1 and 1→0. The cross_feedback counterexample only tests 0→1, but the skill's claim remains valid as in_bucket examples include both directions. No other cells are affected by this action, and the rule applies exclusively to button I.

## P02-014

When the action is 'A' and the before state's 'A' is 0, the next state's 'A' becomes 1, and all other cells remain unchanged. This rule applies specifically to the glyph 'g1' associated with button 'A', ensuring that clicking 'A' toggles its value from 0 to 1 if it was 0, leaving other cells unaffected. However, when 'A' is 1, the rule does not apply, and the effect is not defined by this skill.

## P02-015

Clicking button B (glyph g3) flips its value. If the cell was 0, it becomes 1 and other cells remain unchanged. If the cell was 1, it becomes 0 and toggles the neighbor C.

## P02-016

When the action is 'C', flipping its value regardless of its initial state. This rule applies specifically to button C, as its glyph 'g2' shares transition logic with other 'g2' buttons, but the observed effect consistently toggles cell C's value irrespective of its prior state, contradicting the earlier claim that it only flipped when C was 0. The cross_feedback examples show that flipping occurs even when C is 1, invalidating the prior condition. The in_bucket examples align with this revised rule, as they show C toggling from 0 to 1, while counterexamples demonstrate toggling from 1 to 0, confirming the universal flip behavior. The uncertain case remains untestable due to the rule's condition being met (C=1) but the action not triggering a flip, though this may reflect an edge case or unobserved behavior. The rule now accounts for all observed outcomes without exception.

## P02-017

When the action is D, the clicked cell (D) flips its value, and all other cells remain unchanged. This applies regardless of the initial value of D.

## P02-018

When the action is clicking button E, flip the clicked cell (E) regardless of its previous state. All other cases are left open.

## P02-019

When the action is clicking a cell with glyph 'g1' and its value is 0, flip it to 1 and leave all other cells unchanged. If the cell is 1, no change occurs.

## P02-020

When the action is G, flip G and flip H if G was 1; otherwise, leave it unchanged. If G was 0, only flip G. If G was 1, flip G and flip H. All other actions leave the board unchanged. The update for G depends on its original value and affects H only when G was 1. Other cells remain unchanged regardless of the action. The rule separates cases based on G's original state and the specific action G. Uncertainty remains for actions not involving G and their interactions with other cells not tested here. The revised condition explains the observed changes in positive examples and counterexamples by linking G's state to its own and H's transformation, ensuring consistency across all tested scenarios.

## P02-021

When the action is H, the cell H is toggled. The rule applies when the clicked cell is H, flipping its value from 0 to 1 or 1 to 0, with no other changes to the board.

## P02-022

When the action is 'I', flipping its value changes it from 0 to 1 or 1 to 0. The rule applies universally to all states of button I, with no exceptions. Other cells remain unaffected by this action. The observed effect is a direct flip of the clicked cell's value, independent of its prior state. This rule is consistent with all examples, including counterexamples that previously contradicted the original claim, as they now align with the corrected understanding of the update mechanism. The prior assertion that I=1 would leave it unchanged was incorrect, as evidenced by the cross-feedback data showing consistent flipping behavior regardless of initial state. The rule is deterministic and applies uniformly to all instances of action 'I'.
