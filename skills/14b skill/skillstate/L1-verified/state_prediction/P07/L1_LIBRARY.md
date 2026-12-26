# L1 Skill Library

## P07-001

When clicking a 'g2' glyph (button A) and the clicked cell's value is 1, flip the clicked cell (regardless of the right neighbor's value) and flip the immediate right neighbor (cell B) only if the right neighbor's value is 1. This is supported by the positive example where before state '110001100' flips A (1→0) and B (1→0) because B was 1. Counterexamples show that when B is 0, A flips (1→0) but B remains 0, confirming the rule applies to A unconditionally and B conditionally. The condition is testable by checking the clicked cell's value before the action; if it is 1, flip A and flip B only if B is 1. Other cases are not specified here.

## P07-002

When the action is A (glyph g2), the clicked cell (A) always flips its value regardless of its previous state. This is supported by both the in_bucket examples (where A=1 flips to 0) and the cross_feedback counterexamples (where A=0 flips to 1). The condition is testable by checking if the action is A, and the update is to flip the value at position 0 while leaving all other cells unchanged.

## P07-003

When a g3 button (like B) is clicked, if its value is 1, it flips to 0. However, this rule does not account for neighbor changes observed in counterexamples, where clicking B (value 1) also alters adjacent cells like A (g2). The condition must include both the clicked cell’s value and neighbor-specific rules, but current data only confirms the self-flip when B is 1. Neighbor effects remain unexplained and require further evidence to define their dependency on glyphs or states.

## P07-004

Clicking button C (glyph g1) toggles its value (0↔1) regardless of its initial state, with no effect on neighboring cells. The condition is that the action is performed on C, as all examples show C's value flipping (from 1→0 in in_bucket and 0→1 in cross_feedback). The original rule incorrectly restricted the condition to C=1, but the counterexample demonstrates that the toggle applies universally. Other cases (e.g., unobserved initial states) remain open.

## P07-005

When clicking a g3 button (D), if the clicked cell is 1, it flips to 0 with no effect on neighbors. This is supported by seven consistent transitions where D was 1 before the click and became 0, while neighbors remained unchanged. The counterexample (D=0 before click) does not contradict the rule, as the condition requires the cell to be 1. The rule holds for all observed cases where the pre-click value of D was 1, and the single counterexample falls outside this condition, leaving unobserved cases open.

## P07-006

When a g3 button is clicked and its value is 1, it flips to 0. The next state is computed by changing the clicked cell's value from 1 to 0, with no effect on neighbors. This rule applies unconditionally to g3 buttons when their current value is 1, as observed in both transitions where E (g3) changed from 1 to 0. Other cases (e.g., clicking a 0) remain unconfirmed and are marked tentative due to insufficient data.

## P07-007

When the action is on a button with glyph g2 and the clicked cell is 1, flip it to 0 and leave all other cells unchanged. This rule applies because all observed transitions involve the clicked cell (F) being 1 before the action, resulting in a flip to 0 with no changes to neighboring cells, indicating a self-stencil effect for glyph g2 when the clicked value is 1.

## P07-008

When the action is G (glyph g1), if the clicked cell is 1, it flips to 0. This is determined by observing that in all provided transitions, clicking G when its value is 1 results in a state change where only the clicked cell (position 6) changes from 1 to 0, with no other cells affected. The rule applies unconditionally when the clicked cell is 1, but cases where the clicked cell is 0 are not covered by the given examples and remain tentative.

## P07-009

When the action H is performed, if the clicked cell (H) is 1, flip both H and its right neighbor (I). This is determined by observing that in all provided transitions, the before state has H as 1, and the next state flips both H and I from 1 to 0, with no changes to other cells. The rule applies unconditionally when H is 1, affecting only the clicked cell and its right neighbor.

## P07-010

When button H (glyph g2) is clicked, it always flips (0→1 or 1→0). If the right neighbor (cell I) is 1, it also flips to 0. This reconciles in_bucket examples (H=1→0, I=1→0) with cross_feedback counterexamples (H=0→1, I=1→0). The condition depends on the clicked cell's value (always flipped) and the right neighbor's value (flips only if 1), explaining why I changes in both cases but not when I is 0. The original rule incorrectly restricted H=1, but the correct rule applies universally to H's click, regardless of its state.

## P07-011

When the action 'I' is performed and the clicked cell (I) is 1, it flips to 0, with no changes to neighboring cells. The rule applies unconditionally to the clicked cell's value, flipping it from 1 to 0, and leaves all other cells unchanged. This is consistent across all provided transitions where the before state has '1' at position 8 (cell I) and the next_state reflects this change to '0'.

## P07-012

Clicking button B (glyph g3) flips itself and its left neighbor (A) only when B is 1 and A is 0. The condition is that B is 1 and A is 0, which triggers flipping both. This is supported by positive examples where B=1 and A=0, leading to both flipping. Counterexamples with B=1 but A=1 show only B flips, and cases with B=0 are left unobserved as they may involve different rules.

## P07-013

When the action is B (glyph g3), if the clicked cell (B) is 0, flip it and its left neighbor (A). The next state is computed by flipping the clicked cell and its left neighbor from their original values, leaving other cells unchanged. This rule applies to the observed transitions where B was 0 before the click, and the effect changed A and B from 0 to 1. Other cases, such as when B is 1, are not covered here and remain tentative.

## P07-014

When the action is A (glyph g2) and the clicked cell is 0, flipping it to 1 while leaving all other cells unchanged. This is inferred from transitions where clicking A on a 0-value cell results in only the first bit changing from 0 to 1, with no neighbor effects, suggesting a self-only stencil and a rule that applies only when the clicked cell is 0.

## P07-015

When the action is B (glyph g3) and the clicked cell is 0, it flips to 1, and neighbor A flips to 1 if it was 0, or remains 1 if it was already 1. The in_bucket example shows B=0→1 with A=1→1 (unchanged), while cross_feedback reveals cases where A=0→1. This reconciles the rule with both groups: the neighbor flips to 1 regardless of its original value, but only appears to change when it was 0. The condition is: clicked cell is 0, and the update is B=1 and A=1 (if A was 0 or 1).

## P07-016

When the action is C, if the clicked cell (C) is 0, it flips to 1, with no effect on other cells. This is inferred from transitions where all before states had C as 0, and the next_state showed C as 1, while other cells remained unchanged. The rule is tentative as there are no examples where C was 1 before the action.

## P07-017

When the action is clicking a g3 button (like E) that is in state 1, the clicked cell flips to 0, and its left neighbor (D) flips from 0 to 1. This rule applies unconditionally when the clicked cell is 1, based on the observed transitions where all before states had E as 1 and D as 0, resulting in E becoming 0 and D becoming 1. The effect depends on the clicked cell's value and the original state of the left neighbor, with the neighbor's value being set to 1 when the clicked cell was 1 and the neighbor was 0.

## P07-018

When the action E is performed on a cell with value 0 (glyph g3), the clicked cell (E) and its left neighbor (D) are flipped to 1. This is determined by observing that in all provided transitions, clicking E when it is 0 results in flipping both E and D, with no changes to other cells. The condition is the clicked cell's value being 0, and the effect applies to the clicked cell and its left neighbor.

## P07-019

When the action is D (glyph g3), the clicked cell (D) is toggled (0 becomes 1, 1 becomes 0), regardless of its previous value. This is supported by both in_bucket examples (D=0 flipped to 1) and cross_feedback counterexamples (D=1 flipped to 0), which together indicate a toggle rule. The initial hypothesis incorrectly assumed D=1 remained unchanged, but counterexamples show D=1 is flipped to 0, confirming the toggle applies universally. The rule is testable by checking D’s value before the action and observing its negation in the next state.

## P07-020

Clicking a g3 button (like E) when its value is 0 flips the cell to 1, with no changes to neighboring cells. This is inferred from the before state '101101101' (E=0) transitioning to '101111101' (E=1), where only the clicked cell changes, indicating a self-only stencil and a flip of 0→1 for g3 when the cell is 0.

## P07-021

When the action 'F' (glyph g2) is clicked and the clicked cell's value is 0, it flips to 1, with no changes to other cells. This is determined by observing that in all provided transitions, the clicked cell (index 5) was 0 before the action and became 1 in the next state, while all other cells remained unchanged. The rule applies specifically when the clicked cell is 0, as this condition is consistently met across all examples.

## P07-022

When the action is G (glyph g1) and the clicked cell is 0, it flips to 1, with no changes to other cells. This is inferred from all observed transitions where the before state had G as 0, resulting in G being set to 1 in the next state, while all other cells remain unchanged. The rule applies only when the clicked cell is 0; cases where the clicked cell is 1 are not observed and remain unclassified.

## P07-023

When the action is H (glyph g2), the clicked cell (H) and its right neighbor (I) are flipped only if the clicked cell was 0 before the action. If the clicked cell was 1, only H is flipped. This condition separates the consistent cases (where H was 0, flipping both H and I) from the counterexamples (where H was 1, flipping only H). The rule aligns with observed transitions, as all in_bucket examples had H=0 and cross_feedback counterexamples had H=1.

## P07-024

When clicking button H (glyph g2) with a value of 0, the clicked cell (H) flips to 1. If neighbor I (position 9) is 1, it also flips to 0; otherwise, it remains unchanged. This aligns with in_bucket examples where I=0 (no change) and counterexamples where I=1 (flips to 0). The rule depends on the clicked cell's value and the neighbor's original value, as per the task guide. Cases where I's value is unobserved remain open.

## P07-025

Clicking button I (glyph g1) flips the clicked cell's value (0↔1) regardless of its initial state. The condition is that the action occurs on a cell with value 0 or 1, and the update flips the cell's state. Positive examples show flips from 0→1, while counterexamples demonstrate flips from 1→0, confirming the rule applies universally. The original claim was overly restrictive, as both transitions are valid. Neighboring cells remain unchanged in all cases.
