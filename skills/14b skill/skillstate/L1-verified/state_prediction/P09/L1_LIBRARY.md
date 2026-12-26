# L1 Skill Library

## P09-001

When clicking button A (glyph g2), if the clicked cell is 1, it flips to 0, and all other cells remain unchanged. This is supported by 6 consistent examples where A was 1 and flipped to 0 without affecting others. The two counterexamples involve A being 0 before the click, which the rule does not address, as it only specifies behavior for when the clicked cell is 1. The rule does not claim to handle 0→1 flips, so these cases do not contradict the condition.

## P09-002

Clicking button B (glyph g3) toggles its own value from 1 to 0 when the clicked cell is 1, as observed in all provided transitions where B=1 before the action. The rule is consistent with the in_bucket examples showing B=1→0 updates without neighbor effects. Cross_feedback examples with B=0 before the action are not counterexamples since the rule applies only when the clicked cell is 1. No evidence supports neighbor interactions for glyph g3 in this dataset.

## P09-003

When the action is D (glyph g1), if the clicked cell (D) is 1 before the click and the down neighbor (G) is 1, flip D, its right neighbor (E), and G. This condition aligns with in_bucket examples where D=1 and G=1, resulting in the predicted next_state. However, cross_feedback counterexamples show that when G=0 before the click, even if D=1, G remains unchanged, contradicting the rule. The distinction lies in G’s pre-action state, which separates consistent cases (G=1) from inconsistent ones (G=0). Cases where D=0 or G=0 remain unverified, as the rule’s scope is limited to D=1 and G=1.

## P09-004

When action D is performed, if the clicked cell (D) is 1, flip D and its right neighbor (E). The next state is computed by flipping these two cells. Other cases (when D is 0) are not determined from the given examples.

## P09-005

When the action D (glyph g1) is clicked and the clicked cell is 1, flip the clicked cell (D) and the cell directly below it (G). This rule applies regardless of the neighbor's original value, as observed in the transitions where both D and G changed from 1 to 0 when the condition was met.

## P09-006

When the action D (glyph g1) is clicked, if the clicked cell (position D, index 3) is 1, it flips to 0. However, this only holds when neighboring cells are 0, as counterexamples show that clicking D when it is 1 and neighbors are 1 also flips E and G. The original rule omitted neighbor dependencies, leading to inconsistencies. Positive examples confirm the clicked cell flips when it is 1, but the effect on other cells depends on their original values, which the initial condition did not address.

## P09-007

When clicking a button with glyph g1, if the clicked cell is 1, flip the clicked cell and its right neighbor. The next state is computed by flipping the clicked cell (E) and its right neighbor (F), leaving all other cells unchanged. This aligns with the in_bucket example where flipping E (1→0) and F (1→0) produced the expected next state. Counterexamples show inconsistent neighbor flips, but the rule focuses on the right neighbor as per the observed flips in the in_bucket case.

## P09-008

When the action is E (glyph g1), if the clicked cell's value is 1, flip it to 0 and leave all other cells unchanged. This applies to the observed transitions where clicking E (which was 1) resulted in its state changing to 0 without affecting neighbors, indicating a direct self-flip rule for glyph g1 when the cell is 1. The condition is testable by checking the clicked cell's value before the action, and the update is computed by flipping the clicked cell's state while keeping others the same. Counterexamples where neighbors changed or E flipped from 0 to 1 remain unobserved cases, as the rule is consistent with the positive examples provided.

## P09-009

The rule for glyph g2 is that clicking it when its value is 1 flips it to 0 and affects specific neighbors. However, counterexamples show that neighbors like E (left) and C (above) may flip if their original value was 0. The in_bucket example contradicts this by showing no neighbor changes when neighbors were 1. This inconsistency suggests the rule depends on both the clicked cell's value and the neighbor's original state, but the exact conditions remain uncertain due to limited data.

## P09-010

When the action is clicking button G (glyph g3) and the clicked cell's value is 1, the cell is flipped to 0, with no changes to other cells. This is determined by observing that in all provided transitions, clicking G when it is 1 results in its value being toggled to 0, while all other cells remain unchanged. The rule applies unconditionally when the clicked cell is 1, as the before states in all transitions had G set to 1, and the effect consistently flips it to 0 without affecting neighbors.

## P09-011

When the action is H (glyph g3), if the clicked cell (H) is 1, flip it to 0. This rule applies only when the clicked cell is 1, as all observed transitions show H changing from 1 to 0 with no effect on neighboring cells. The self-stencil rule flips the clicked cell independently of its neighbors, and the condition is testable by checking the clicked cell's value before the action.

## P09-012

When the action is clicking a cell with glyph g1, the clicked cell's value is flipped. This applies when the clicked cell's value is 1, changing it to 0, and when it is 0, changing it to 1. The rule is unconditional on the cell's state, relying solely on the glyph and the action of clicking.

## P09-013

The rule applies when a g2 button is clicked and its value is 0, flipping it to 1 with no neighbor changes. This is supported by consistent examples where the clicked cell was 0 and flipped to 1 without affecting others. Counterexamples involve cases where the clicked cell was 1, violating the 0 condition, thus not triggering the rule. The distinction lies in the pre-action value of the clicked cell: the rule only activates when it is 0. Other cases remain unobserved.

## P09-014

Clicking button C (glyph g2) flips the clicked cell and its left neighbor (B) if the clicked cell is 1. This is inferred from transitions where the before state had C=1, and the effect flipped both C and B. The rule applies when the clicked cell is 1, leaving other cases open as they are not observed in the provided examples.

## P09-015

When the action is C (glyph g2), the clicked cell (C) and its left neighbor (B) flip if B is 0, regardless of C's initial value. The in_bucket examples confirm this, as B was 0 and both flipped. Cross_feedback counterexamples where B was 0 and C was 1 also triggered both flips, contradicting the original condition that required C=0. The revised rule aligns with all cases where B=0, flipping both, and when B=1, only C flips. This separates the groups, as the effect depends solely on B's value.

## P09-016

When the action is B (glyph g3), the clicked cell's value is flipped. This applies when the clicked cell is 0 or 1, as the effect consistently toggles the value of the clicked cell (B) from 0 to 1 or 1 to 0, with no changes to neighboring cells. The rule is unconditional on the clicked cell's state, as all observed transitions show the same effect of flipping the clicked cell's value.

## P09-017

Clicking a g2 button (like F) when it is 1 flips the clicked cell and its up and left neighbors from their original values. The in_bucket example confirms this, but cross_feedback counterexamples show inconsistencies, such as when the up neighbor (C) or left neighbor (E) remains unchanged despite the rule's prediction. These discrepancies suggest the rule may have exceptions or depend on unobserved variables. The condition remains partially supported by the in_bucket example but contradicted in some cases, leaving the exact mechanism uncertain.

## P09-018

When the action F (glyph g2) is clicked and the clicked cell is 0, flip the clicked cell (F) and its up (C) and left (E) neighbors. This rule applies regardless of the initial values of the neighbors, as the effect consistently flips these three cells when the clicked cell is 0. The condition is testable by checking the value of the clicked cell in the 'before' state.

## P09-019

When the action F (glyph g2) is clicked and the clicked cell is 0, flip the clicked cell and the cell above it (C) to 1. This applies if the clicked cell is 0, and the neighbor (cell above) is 0, resulting in both becoming 1. Other cells remain unchanged.

## P09-020

When clicking button C (glyph g2) with value 0, it flips to 1. If neighbor B is also 0, it flips to 1; otherwise, B remains unchanged. This explains both consistent cases (B=1, no change) and counterexamples (B=0, flipped). The condition hinges on the clicked cell's value (0) and the state of neighbor B, distinguishing scenarios where B changes or remains unaffected.

## P09-021

When action D (glyph g1) is performed on a cell with value 0, flip the clicked cell to 1 and flip its right (E) and down (G) neighbors if they were 1; otherwise, leave them unchanged. This rule applies when the clicked cell is 0, and only affects the clicked cell and its right/down neighbors based on their original values.

## P09-022

When clicking a g1 button (like D), if the clicked cell is 0, flip it to 1 and flip the right neighbor (E) from 1 to 0. This applies to all transitions where the clicked cell is 0, with no other varying conditions observed.

## P09-023

When the action is on a g1 button (like D), if the clicked cell is 0, toggle itself and the down_right neighbor (G). The next state is computed by flipping the clicked cell and the down_right neighbor if the clicked cell was 0. This rule is tentative due to limited examples.

## P09-024

When clicking button D (glyph g1), if the clicked cell is 0, flip it to 1; otherwise, leave it unchanged. This rule applies when the before state has D (position 3) as 0, resulting in a state_diff where D's value changes from 0 to 1. If D is 1, no change occurs. The condition is testable by checking the value of the clicked cell in the before state, and the next state is computed by flipping D's value if it was 0, with all other cells unchanged.

## P09-025

When the center cell (E) with glyph g1 is clicked and its value is 0, it flips itself and its right (F) and down (H) neighbors. This rule applies to transitions where the clicked cell is 0, flipping the target cell and its specified neighbors. The condition is testable by checking the clicked cell's value before the action, and the effect is computed by flipping the specified cells simultaneously using the original board state. This rule is tentative as it is inferred from two examples with the same pre-condition. Counterexamples where E=0 but H or F did not flip suggest potential inconsistencies in the rule's application or unobserved boundary conditions.

## P09-026

Clicking a g1 button (like E) when it is 0 flips the clicked cell and its right neighbor (F), changing their values from 0 to 1 and 1 to 0 respectively, while all other cells remain unchanged. This rule applies when the clicked cell is 0, as observed in the transitions where E was 0 before the action, and the right neighbor (F) was 1, resulting in their values being flipped.

## P09-027

Clicking button F (glyph g2) when its value is 1 flips the left neighbor (E) and itself (F), but only if the left neighbor's value is 0. In cases where the left neighbor is 1, only the clicked cell (F) flips, and additional changes like C flipping may occur due to other unaccounted factors, though these remain uncertain.

## P09-028

When the action E (glyph g1) is clicked, if the clicked cell (E) is 0, it flips itself and the cell directly below (H). This is supported by in_bucket examples where E=0 in 'before' and only E and H change. However, cross_feedback counterexamples show inconsistencies: some cases with E=0 fail to flip H or involve unintended changes to F. The rule holds for E=0 cases where H flips and no other cells change, but exceptions exist when E=0 and additional cells are affected. The condition remains testable by checking E's value in 'before' and verifying only E and H are flipped.

## P09-029

When the action is F (glyph g2), if the clicked cell (F) is 0, flip the clicked cell and its left neighbor (E). This is determined by observing that in all provided transitions, clicking F on a 0-value cell results in flipping both F and E from 0 to 1, with no changes to other cells, indicating the rule applies specifically when the clicked cell is 0 and affects only the self and left neighbor.

## P09-030

Clicking button E (glyph g1) flips its value from 0 to 1 when it is initially 0, with no effect on neighboring cells. The condition is that the clicked cell must be 0 in the before state, and the update applies only to the clicked cell, leaving all other cells unchanged.

## P09-031

When a g2 button is clicked and its value is 0, it flips to 1. However, counterexamples show that other cells sometimes change, suggesting the rule may depend on additional factors like neighbor states or other conditions not captured in the current hypothesis. The positive example aligns with the rule, but the counterexamples indicate unobserved variability, leaving other cases open.

## P09-032

When clicking button G (glyph g3) with a value of 0, the next state flips G to 1 while leaving all other cells unchanged. This is supported by 10 consistent examples where G=0 before the action and only G changes. The cross_feedback case with G=1 is not a counterexample, as the rule applies only when the clicked cell is 0. No contradictions exist, and the uncertain case arises from untested conditions outside the stated rule.

## P09-033

When the action is H (glyph g3) and the clicked cell (H) is 0, flipping it to 1 and leaving all other cells unchanged produces the observed effect. This rule applies to all provided transitions where H's state was 0 before the click, resulting in a state change of +1 at position 7 (H) and no other modifications.

## P09-034

When the action is I (glyph g1), if the clicked cell is 0, flip it to 1. This is inferred from transitions where the before state's 8th position (cell I) is 0, and the next_state flips it to 1, with no changes to other cells. The rule applies unconditionally to the clicked cell, toggling its value based on its initial state, but the observed examples only show the 0→1 case, making the condition tentative for other states.
