# L1 Skill Library

## P03-001

Clicking button A (glyph g2) flips the clicked cell regardless of its state, as evidenced by consistent transitions where A toggles between 0 and 1 in both positive examples and the counterexample. The original claim limited the flip to state 1, but the counterexample (A=0 flipping to 1) demonstrates the rule applies universally. Neighboring cells remain unchanged in all cases, confirming the self-only stencil for glyph g2.

## P03-002

Clicking a g1 button when its value is 1 flips the clicked cell, its right neighbor, and its down neighbor.

## P03-003

When the action is clicking button B (glyph g1) and the clicked cell is 1, flip the clicked cell (B), its right neighbor (C), and the cell directly below it (E). This rule applies unconditionally to the observed transitions where the clicked cell was 1, and the effect consistently flips these three positions. Other cases, such as when the clicked cell is 0, are not covered by this rule and remain tentative.

## P03-004

When the action is C (glyph g2) and the clicked cell is 1, flip the clicked cell (C) and its left neighbor (B). This rule applies when the before state has C=1, and the next state is computed by flipping B and C, leaving all other cells unchanged. The observed transitions confirm that clicking C with C=1 consistently flips B and C, while other cells remain the same. This rule is tentative as it is derived from examples where C was 1, and the effect on other states (e.g., C=0) is not observed.

## P03-005

When the action is B (glyph g1) and the clicked cell (B) is 1, flip the clicked cell (B), its right neighbor (C), and the cell directly below (E). This aligns with in_bucket examples where B=1 and flips occurred for all three cells, while counterexamples with B=0 show only B flips, confirming the effect depends on B's original value. The rule does not apply when B=0, as observed in cross_feedback where C and E remained unchanged.

## P03-006

When the action is B (glyph g1), if the clicked cell is 1, flip the cell itself, its right neighbor (C), and its down neighbor (E). This rule applies based on the observed transitions where clicking B with a value of 1 resulted in toggling those specific cells, while other cells remained unchanged. The condition is testable by checking the clicked cell's value before the action, and the next state is computed by flipping the specified neighbors using the original board state.

## P03-007

When the action is clicking button F (glyph g2), flip the clicked cell (F) and its up (C) and left (E) neighbors only if the clicked cell was 1 before the click. This condition separates positive examples (where F=1 and C/E flipped) from counterexamples (where F=0 and only F flipped). The rule depends on the pre-action value of F, not the neighbors. The update toggles F, and if F=1, toggles C and E using their original values. This aligns with evidence showing neighbor flips occur exclusively when F=1.

## P03-008

When the action F (glyph g2) is clicked and the clicked cell is 1, flip the clicked cell (F), its up neighbor (C), and its left neighbor (E). This is determined by comparing the before state '011001110' and next_state '010010110', where positions 2 (C), 4 (E), and 5 (F) are flipped. The condition is that the clicked cell value is 1, and the effect applies to the clicked cell, its up neighbor, and left neighbor. Other cases remain untested and are tentative.

## P03-009

Clicking button D (glyph g3) toggles its value (0↔1) regardless of its initial state, with no effect on neighboring cells. The original claim incorrectly restricted flipping to when D was 1, but counterexamples show D=0 also flips to 1. All in_bucket examples and cross_feedback cases confirm that clicking D always toggles its value, regardless of whether it was 0 or 1 before the action, while neighbors remain unchanged.

## P03-010

The rule applies when button E (glyph g3) is clicked, regardless of its value in the before state. Clicking E flips its value (0→1 or 1→0) while leaving other cells unchanged. This is supported by 11 consistent examples where E=1 flipped to 0, and cross_feedback counterexamples where E=0 flipped to 1, confirming the rule applies universally to E. The initial hypothesis was incomplete, but the evidence shows the rule operates on E's current value, not a conditional state.

## P03-011

When clicking button G (glyph g3), if the clicked cell is 1, it flips to 0 and no other cells change. This is determined by observing that all provided transitions have G's value as 1 before the click, and the next state consistently shows G's value as 0 with no other modifications. The condition is testable by checking the clicked cell's value before the action, and the effect applies only when this value is 1. Counterexamples exist where G was 0 before the click, leading to it flipping to 1, which violates the condition as the rule does not address this scenario.

## P03-012

When the action is H (glyph g1), if the clicked cell (H) is 1, flip the clicked cell and its right neighbor (I) from 1 to 0. This is determined by observing that in all provided transitions, clicking H (which is 1) results in H and I changing from 1 to 0, with no other cells affected. The condition is the clicked cell's value being 1, and the effect is flipping the clicked cell and its right neighbor. Other cases (e.g., clicked cell is 0) are not covered by the given examples and remain tentative.

## P03-013

When the action is H (glyph g1), if the clicked cell (H) is 1, flip it and its right neighbor (I). If H is 0, only flip H. This is supported by in_bucket examples where H=1 and both H/I flip, while counterexamples with H=0 show only H flips, contradicting the universal rule claim. The revised condition distinguishes between H=1 (triggering both flips) and H=0 (only H flips), aligning with observed behavior in both positive and counterexamples.

## P03-014

Clicking button I (glyph g1) flips its value regardless of whether it is 0 or 1, with no effect on neighbors. The condition is that the clicked cell is g1, and the update flips its value (0 to 1 or 1 to 0) irrespective of its original state. The original claim incorrectly assumed the cell must be 1 for a flip, but counterexamples show that clicking g1 on 0 also flips it to 1. This revised rule aligns with all observed cases, including the counterexamples where clicking I on 0 caused a flip to 1.

## P03-015

When the action A (glyph g2) is clicked, the clicked cell flips (0 becomes 1 and 1 becomes 0), and all other cells remain unchanged. This rule applies because all observed transitions—both in_bucket examples (clicked cell 0) and cross_feedback counterexamples (clicked cell 1)—show the same self-flip effect without neighbor interaction. The initial claim was incomplete, as counterexamples demonstrated that the rule applies regardless of the clicked cell's initial value, confirming a universal flip condition for glyph g2.

## P03-016

Clicking a g2 button (like C) flips itself and its left neighbor if the clicked cell is 1. The condition is that the clicked cell's value is 1, which is testable from the before state. When this applies, the clicked cell (C) and its left neighbor (B) are flipped: B changes from 0 to 1, and C changes from 1 to 0. This rule is based on the observed transitions where the clicked cell was 1, and the left neighbor was 0 in both cases, resulting in their values being flipped. Other cases (e.g., clicked cell is 0) are not covered here and remain tentative.

## P03-017

When clicking button B (glyph g1), if the clicked cell is 0, it toggles to 1, with no changes to other cells. This is inferred from transitions where the clicked cell was 0, resulting in a state change only at position 1 (B). The rule is tentative as no cases with the clicked cell being 1 are observed in the provided transitions.

## P03-018

When the action is F (glyph g2), if the clicked cell (F) is 1, flip F, its up neighbor (C), and its left neighbor (E). This rule applies when the clicked cell is 1, causing the clicked cell and its specified neighbors to invert their values from 0 to 1 or 1 to 0, as observed in the transitions where F was initially 1 and resulted in changes to C, E, and F.

## P03-019

When the g2 button F is clicked and its value is 1, flip the clicked cell and its up and left neighbors (C and E). This rule applies if the clicked cell is 1, as observed in the transition from before state 110001001 to next_state 111010001, where F (index 5) flips from 1 to 0, and neighbors C (index 2) and E (index 4) flip from 0 to 1.

## P03-020

When the action is C (glyph g2) and the clicked cell is 0, flipping it to 1 produces the observed effect. The next state is computed by changing the clicked cell (position 2) from 0 to 1 while leaving all other cells unchanged. This rule applies only when the clicked cell is 0; cases where it is 1 are not covered by the provided examples and remain tentative.

## P03-021

When the action is D (glyph g3) and the clicked cell (D) is 0 in the before state, clicking it flips D to 1, with no changes to other cells. This is inferred from all transitions where D was 0 before the action, resulting in D becoming 1 while other cells remain unchanged, indicating a self-only stencil rule for glyph g3 when the clicked cell is 0.

## P03-022

When the action is performed on a cell with glyph g3, flip the clicked cell's value (0 to 1 or 1 to 0) and leave all other cells unchanged. The original rule incorrectly restricted flipping to 0→1, but counterexamples show that clicking g3 cells with value 1 also triggers a flip to 0. This aligns with the task's instruction that clicking a 0 or 1 can affect neighbors differently, though no neighbor changes are observed here. The rule now accounts for both cases, resolving contradictions in cross_feedback where g3 cells with value 1 were flipped to 0.

## P03-023

When the action is F (glyph g2) and the clicked cell is 0, flip it to 1. This is based on the observed transitions where the clicked cell (position 5) was 0 in all before states and changed to 1 in next_state. The rule applies only when the clicked cell is 0; other cases are not determined by the given data.

## P03-024

When clicking a button with glyph g3 (like G), if the clicked cell is 0, it flips to 1. This is observed in all provided transitions where the before state has G as 0, and the next_state shows G changing to 1, with no other cells affected. The rule applies unconditionally to g3 buttons when the clicked cell is 0, as the effect consistently flips only the clicked cell in these cases.

## P03-025

When the action is clicking button H (glyph g1) and the clicked cell's value is 0, it flips to 1, with no other cells affected. This is inferred from the transitions where H's state changes from 0 to 1 in all observed cases, and no neighboring cells are modified. The rule applies conditionally based on the clicked cell's initial value, as the same glyph may behave differently depending on the state.

## P03-026

Clicking button I (glyph g1) toggles its own state from 0 to 1 when it is in state 0, with no effect on neighboring cells. The rule applies unconditionally to g1 buttons when their value is 0, flipping them to 1 and leaving all other cells unchanged. Counterexamples involve button I being in state 1 before the click, where the rule does not apply, but the observed flip to 0 suggests an unmentioned behavior for g1 buttons in state 1. The condition separating valid cases from counterexamples is the pre-click value of button I: the rule only triggers when it is 0, and cases with I=1 are outside its scope.
