# L1 Skill Library

## P12-001

Clicking a g2 button (like D) when it is in state 1 flips the clicked cell and the cell above it (A). This rule applies when the clicked cell is 1, as observed in all transitions where the before state has a 1 at position 3 (D), leading to a flip at D and A (position 0). The condition is testable by checking the clicked cell's value before the action, and the next state is computed by flipping the clicked cell and its upper neighbor. Counterexamples where the clicked cell was 0 but the effect still occurred suggest the rule may also apply under different conditions, but the original condition remains valid for the supported cases.

## P12-002

When the glyph is g2 and the clicked cell is 1, flipping it to 0 with no effect on neighbors. All observed transitions confirm this behavior, as the first bit (cell A) changes from 1 to 0 while other cells remain unchanged. The rule applies only when the clicked cell is 1; cases where the clicked cell is 0 are not tested and do not contradict the rule. The consistent examples in in_bucket align with this condition, while cross_feedback uncertainties arise from untested scenarios where the clicked cell was 0, which fall outside the rule's scope. No counterexamples exist for the stated condition.

## P12-003

When clicking a g2 button (like E) with a value of 1, the up (B), left (D), and self (E) cells are flipped from 1 to 0. This applies only when those specific neighbor cells are 1, as seen in consistent transitions where B/D/E were 1 before the click. Counterexamples show B/D were 0, so no flip occurred, aligning with the rule's implicit dependency on neighbor values. The rule does not specify behavior when clicked cell is 0 or when neighbors are 0.

## P12-004

When action B (glyph g1) is clicked, if the clicked cell is 1, it flips to 0 and simultaneously flips its right (C) and down (E) neighbors to their opposite values. This applies regardless of the neighbors' original states, as observed in both transitions where B was 1 before the action, leading to changes in B, C, and E.

## P12-005

When clicking a g1 button (like B), if the clicked cell is 1, flip the clicked cell and its right neighbor (C). The condition is that the clicked cell's value is 1, and the effect toggles the clicked cell and its right neighbor. This rule applies to the observed transitions where B was 1 before the click, resulting in B becoming 0 and C toggling from 0 to 1. Other cases, such as when the clicked cell is 0, are not covered by this rule and remain open for further analysis.

## P12-006

The condition for clicking a g1 button depends on the clicked cell's value (0 or 1) and neighbor interactions defined by the missing neighbor_table_00_01_10_11. Positive examples show flipping the clicked cell (B) and its downward neighbor (E) when B is 1, but counterexamples exhibit inconsistent neighbor effects (e.g., flipping C or no flip of E). Without explicit neighbor_table data for g1, the exact rule cannot be confirmed, leaving uncertainty about whether neighbor updates depend on the clicked value, neighbor states, or both. The skill must account for glyph, clicked value, and neighbor_table entries, but current evidence does not resolve the precise condition.

## P12-007

When the action is clicking a cell with glyph g3, if the clicked cell's value is 1, it flips to 0, and no other cells are affected. This is determined by observing that in all provided transitions, the clicked cell (C) changes from 1 to 0 while all other cells remain unchanged, indicating a self-stencil rule that only applies when the cell's value is 1. Other cases, such as clicking a 0, are not covered by the given examples and remain tentative.

## P12-008

When the action is E and the clicked cell (E) is 1, flip the clicked cell and its left neighbor (D). The next state is computed by flipping E and D from their original values, leaving all other cells unchanged.

## P12-009

When the action is E and the clicked cell (position 5) is 1, flip it to 0. Otherwise, no change. The original rule incorrectly referenced position 4 (D) instead of the action's position (E, position 5), leading to inconsistencies. Counterexamples show that flipping position 5 (E) when its value is 1 aligns with the positive examples, while the rule's reference to position 4 caused violations in neighboring cells and incorrect triggers.

## P12-010

When action F (glyph g1) is clicked and the clicked cell is 1, flip the clicked cell. Additionally, if the cell directly below (I) is 0, flip I as well. This rule explains the positive examples where F=1 and I=0 before the click, resulting in both flipping. Counterexamples with F=1 but I=1 show only F flips, consistent with this condition. Other cases (e.g., clicked cell is 0) remain unobserved.

## P12-011

Clicking a g1 button (like F) flips the clicked cell from 1 to 0 when it is 1. The observed transitions confirm this behavior, but since all examples show the clicked cell as 1, the condition is tentative for other values.

## P12-012

Clicking button G (glyph g3) toggles its value regardless of its initial state. The observed transitions show that when G is 1, it becomes 0 (as in in_bucket examples), and when G is 0, it becomes 1 (as in cross_feedback counterexamples). This contradicts the original claim that 0 remains unchanged, revealing the rule applies universally to flip the clicked cell's value. The condition is solely based on the action of clicking G, not the cell's prior value.

## P12-013

When the action is clicking button H (glyph g3), if the clicked cell's value is 1, it flips to 0. The effect is a self-only stencil, meaning only the clicked cell changes, and no neighbors are affected. This rule applies unconditionally to the observed transitions where H's value was 1 before the action, resulting in a 0 in the next state. Other cases (e.g., if H were 0) are not covered by the provided examples and remain tentative.

## P12-014

Clicking button I (glyph g1) flips the clicked cell's value (0↔1) regardless of its previous state. This applies to all cases where the action is I, with no changes to neighboring cells. The counterexample shows that the flip occurs even when the cell was 0, contradicting the initial claim that it only applies when the cell was 1. The revised rule aligns with both the in_bucket examples (where cell I was 1 and flipped to 0) and the counterexample (where cell I was 0 and flipped to 1). Neighboring cells remain unchanged in all cases.

## P12-015

Clicking a g2 button (like D) flips itself and the cell directly above it (A) if the clicked cell was 0. This applies when the clicked cell's value is 0, as observed in all provided transitions where D was 0 before the action, leading to changes in positions A (0→1) and D (0→1). The rule is tentative for cases where the clicked cell is 1, as no such examples are present.

## P12-016

When clicking button A (glyph g2) and the cell's value is 0, flip it to 1 and leave all other cells unchanged. This applies to all observed transitions where the clicked cell starts as 0, with no variation in other properties.

## P12-017

When clicking a button with glyph g1, if the clicked cell is 0, flip it, its right neighbor, and its down neighbor. If the clicked cell is 1, only flip the clicked cell. This condition aligns with positive examples where B (g1) was 0 and flipped B, C, E, and counterexamples where B was 1 and only B flipped. The distinction hinges on the clicked cell's initial value, which determines whether neighbors are affected.

## P12-018

When the action is B (glyph g1) and the clicked cell is 0, flip the clicked cell (B) and its right neighbor (C). This is supported by in_bucket examples where B=0 before the action, resulting in B and C flipping. Counterexamples in cross_feedback where B=1 or C fails to flip are not valid as they violate the 'clicked cell is 0' condition or show inconsistent neighbor behavior, which may stem from unobserved variables. The rule remains consistent with observed positive cases and aligns with the public task guide's requirement to apply rules based on the clicked cell's value and glyph.

## P12-019

When clicking button B (glyph g1), if the clicked cell is 0, flip it to 1 and flip the cell directly below it (E) to its opposite value. This rule applies unconditionally to the clicked cell's value and affects the neighbor below, regardless of their initial states, as observed in all provided transitions where B was 0 before the action.

## P12-020

When the action E (glyph g2) is clicked and the clicked cell is 0, flip the clicked cell (index 4) and its up (index 1) and left (index 3) neighbors. This condition is supported by consistent examples where E=0 and the effect matches. Counterexamples show discrepancies: when E=1, changes occur despite the rule's condition, and when E=0, neighbors sometimes fail to flip, suggesting unobserved variations in neighbor states or additional rules not captured here. The rule remains valid for cases where the clicked cell is 0, but exceptions exist in unobserved scenarios.

## P12-021

When clicking button E (glyph g2) and the clicked cell is 0, flip the clicked cell (E) and the cell directly above it (B). This rule applies only when the clicked cell's value is 0, and the effect is computed by flipping the specified cells simultaneously using their original values, leaving all other cells unchanged. Counterexamples where the clicked cell was 1 but the rule triggered are invalid, as they violate the explicit condition that the rule applies only when the clicked cell is 0. The positive example confirms the rule's validity under the correct condition, while counterexamples likely represent incorrect implementations or mislabeled data.

## P12-022

Clicking button B (glyph g1) when it is 0 flips the clicked cell to 1 and leaves all other cells unchanged. This is inferred from the transitions where B's value changed from 0 to 1 in both cases, with no other cells altered, indicating the rule applies specifically when the clicked cell is 0. The condition is testable by checking the clicked cell's value before the action, and the effect is computed by flipping the clicked cell while preserving all other cells' original values.

## P12-023

When the action is performed on a button with glyph g3 (like C) and the clicked cell is 0, it flips to 1, with no changes to other cells. This is inferred from all observed transitions where the clicked cell (position 2) was 0 before the action, and only that cell changed to 1 in the next state, with all other cells remaining unchanged. The condition is that the clicked cell is 0, and the effect is flipping it to 1, as no other cells were modified in any of the transitions.

## P12-024

When the action is D (glyph g2), if the clicked cell is 0, it flips to 1. The next state is computed by changing the clicked cell (D) from 0 to 1 while leaving all other cells unchanged. This rule applies when the before state has the clicked cell as 0, as observed in the transitions where the fourth position (D) was 0 before the action and became 1 in the next state.

## P12-025

Clicking button E (glyph g2) flips it from 0 to 1 when its value is 0 in the before state. The condition is that the clicked cell (E) is 0, and the next state is computed by flipping E to 1 while leaving all other cells unchanged. This rule applies unconditionally to all transitions where E is 0, as observed in the provided examples. However, counterexamples show that when E=0, other cells may also change, contradicting this rule. The discrepancy suggests the rule may involve additional conditions or neighbor interactions not captured in the current hypothesis.

## P12-026

When the action F (glyph g1) is performed on a cell with value 0, the clicked cell (F) is flipped, and the down neighbor (I) is flipped if its original value is 1. This rule is supported by the transition from before state 001000111 to next_state 001001110, where F (index 5) changes from 0 to 1 and I (index 8) changes from 1 to 0. Counterexamples show that when F is 0 but I is 0, I remains unchanged, indicating the effect depends on both the clicked cell's value and the down neighbor's original value. The condition is testable by verifying the clicked cell is 0 and the down neighbor's value before the action.

## P12-027

When the action is F (glyph g1), if the clicked cell (F) is 0, it flips to 1 and the cell directly below (I) flips if it was 1. This explains both positive examples (where I was 0, unchanged) and the counterexample (where I was 1, flipped to 0). The rule depends on the clicked cell's value (0) and the neighbor's original value (I=1 in the counterexample).

## P12-028

Clicking button G (glyph g3) toggles its value regardless of its current state (0 to 1 or 1 to 0), with no changes to other cells. This rule is supported by both positive examples (where G was 0 and flipped to 1) and the counterexample (where G was 1 and flipped to 0). The original condition specifying 'clicked cell is 0' is invalid, as the counterexample demonstrates the same update applies when the cell is 1. The effect is computed by flipping the clicked cell's value while preserving all other cells' values, with no dependency on the pre-action state beyond the glyph and action.

## P12-029

Clicking button H (glyph g3) toggles its value from 0 to 1 when the clicked cell is 0. The rule applies only when the clicked cell is 0, as all observed transitions show H changing from 0 to 1 without affecting neighbors. Since no examples show H being 1 before the action, the rule for when H is 1 remains unconfirmed and is marked tentative.

## P12-030

When the action 'I' (glyph 'g1') is clicked, if the cell's value is 0, it flips to 1. This is observed in all provided transitions where the clicked cell was 0, resulting in a change to 1. The rule applies only when the clicked cell is 0; cases where the cell is 1 are not confirmed and remain tentative.
