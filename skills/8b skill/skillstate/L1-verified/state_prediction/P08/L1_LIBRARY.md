# L1 Skill Library

## P08-001

Clicking button A (glyph 'g3') sets the values of A and B to 0 if both were 1 before the click. Otherwise, the values remain unchanged.

## P08-002

Clicking button A flips its state from 1 to 0 if it was 1, and leaves all other cells unchanged. This applies when the clicked cell (A) is 1, as observed in all transitions where the effect involves A changing from 1 to 0 while other cells remain the same.

## P08-003

Clicking button B (glyph g1) when its value is 1 and its down neighbor E is 0 flips B to 0 and flips E to 1. This rule applies only when the clicked cell is B with value 1 and neighbor E is 0; otherwise, the effect is undefined.

## P08-004

Clicking a 'g1' cell that is 1 flips it to 0, leaving all other cells unchanged.

## P08-005

When the action is C (glyph g2), the clicked cell's value is flipped (0 becomes 1, 1 becomes 0), and all other cells remain unchanged. This applies when the clicked cell's original value is either 0 or 1, as the effect consistently toggles the cell's state without affecting neighbors.

## P08-006

Clicking button D (glyph g2) when its value is 1 and the cell to its left (button C) is 1 flips the value of the cell to its left (button C) from 1 to 0, while leaving all other cells unchanged.

## P08-007

Clicking a g1 cell flips the clicked cell and updates the cell directly below it to the XOR of the clicked cell's original value and the neighbor's original value. However, this rule is inconsistent across observations, with some counterexamples violating the XOR update for the neighbor. The exact mechanism remains uncertain due to conflicting outcomes in cross_feedback data, though the in_bucket examples align with this rule. The rule applies only when the clicked cell is g1, and the update is deterministic for the clicked cell but variable for the neighbor based on XOR logic, which is not always followed in recorded attempts. Unobserved cases remain open due to conflicting evidence.

## P08-008

Clicking button E flips its value from 1 to 0 if it is currently 1, and leaves other cells unchanged.

## P08-009

Clicking a cell with glyph 'g3' flips its state (0 becomes 1 and 1 becomes 0), leaving all other cells unchanged. This applies regardless of the original state of the clicked cell. The rule is consistent across all observed cases, including counterexamples where the cell was initially 0 or 1. The initial hypothesis was incomplete as it only considered state 1, but evidence shows flipping occurs irrespective of the original value. The rule separates valid and invalid cases by the glyph and the action, not the original state. Other scenarios remain unobserved and open to further testing.

## P08-010

Clicking button G flips its value regardless of its state before the click. Other cells remain unchanged if not specified by rules. The update is deterministic based on the clicked cell's original state, with flips determined by the clicked value. The condition is validated by in_bucket examples where G=1 before the click, resulting in G=0 post-click, and cross_feedback examples where G=0 before the click, resulting in G=1 post-click. The rule applies universally to G, ensuring deterministic outcomes based solely on the clicked value. The skill's condition is fully supported by all tested scenarios, with no contradictions observed.

## P08-011

When the action is H and the before value of H is 1, flipping H and I results in their values being toggled.

## P08-012

Clicking H flips its value from 1 to 0 when it is 1, otherwise unchanged. This applies when the clicked cell (H) is 1, affecting only itself. The rule is triggered by the glyph g3 on H, and the transition depends on the clicked cell's original value.

## P08-013

When the action is 'I' (button I, glyph 'g1'), the next state is the before state with the value of I flipped (0 becomes 1, 1 becomes 0). This rule applies specifically to the 'g1' glyph when the clicked cell is I, and other cells remain unchanged.

## P08-014

When the clicked cell (A) is 0, flipping it to 1 and setting its neighbor (B) to 0 regardless of its value. This rule applies only when A=0, ensuring A→1 and B→0 in all cases, as observed in positive examples where A=0 led to these changes. Counterexamples with A=0 but B unchanged indicate the rule's validity, while cases with A≠0 are excluded from testing the claim. The rule does not specify neighbor behavior beyond B, leaving other cells unaffected. The update preserves all values except A and B, with no chained effects or boundary clipping beyond the stated conditions.

## P08-015

Clicking A toggles its value regardless of its initial state. Other cells remain unchanged. This rule aligns with all positive examples where A's value changes while others stay the same, but contradicts counterexamples where other cells (like B) change unexpectedly. The skill's condition is that the clicked cell's value is toggled, and other cells are unaffected, though exceptions exist in the data. The exact update is: toggle A's value, leave all other cells unchanged. Uncertainty remains about neighbor interactions not observed in the provided examples.

## P08-016

When the action is to click a cell with glyph 'g1' that is in state 0, the clicked cell and the cell directly below it are toggled. This rule applies when the clicked cell is 0 and the glyph is 'g1', ensuring the clicked cell becomes 1 and the cell directly below it (position 4) toggles based on its original value. The rule is specific to the glyph 'g1' and the clicked cell's state, leaving other cases unaddressed.

## P08-017

When the action is B and the value of B is 0, clicking it changes B to 1 and toggles E if E was 0. This rule applies exclusively when B is 0, and the effect includes flipping B and conditionally flipping E based on its original state. Other scenarios, such as when B is 1, are not governed by this rule and remain unspecified.

## P08-018

When the action is clicking button C and the clicked cell (C) is 0, it becomes 1. All other cells remain unchanged.

## P08-019

Clicking button D (glyph g2) flips its state (0→1, 1→0) regardless of its value, with all other cells unchanged. This rule applies when the clicked cell is D, ensuring only D's state changes while preserving other cells. The condition is solely based on the clicked cell's identity and glyph, not its value. Uncertain cases arise when D's value contradicts the rule's effect, but the core condition remains valid for all observed scenarios where D is clicked. The rule separates positive examples (D=0→1) from counterexamples (D=1→0) by consistently applying the flip operation to D, independent of its prior state.

## P08-020

Clicking a g1 button that is 0 flips the button and its down neighbor. However, the down neighbor's flip depends on its original value and the clicked cell's value through a neighbor_table lookup. The rule is not universally applicable and is contradicted by counterexamples where the down neighbor does not flip as expected when the clicked cell is 0 and the down neighbor is 1. The skill's condition remains partially supported but requires further validation against additional cases. The exact update mechanism involves checking the original clicked and neighbor values to determine the neighbor's final state via neighbor_table entries, which are not fully specified in the evidence. The in_bucket examples align with the rule, but cross_feedback shows inconsistencies, leaving some cases unobserved and uncertain. The rule's validity is limited to scenarios where the down neighbor's behavior matches the expected flip, but not all cases are confirmed. The skill's condition is not fully generalizable due to conflicting evidence. The final update involves flipping the clicked cell and applying neighbor_table rules based on the original values, but the specific neighbor_table entries are not fully determined from the given data. The skill's claim is partially supported but not universally applicable, with some counterexamples invalidating its generalization. The exact update mechanism remains partially defined, and the rule's applicability is constrained by the observed evidence. The skill's condition is not fully validated, and the update's specifics are not entirely clear from the provided data. The rule is not universally correct and requires further testing to resolve contradictions. The skill's claim is partially supported but not fully confirmed by the evidence, leaving some cases unobserved and uncertain. The final answer reflects the partial support of the skill's condition and the uncertainty in the update mechanism due to conflicting evidence.

## P08-021

When the action is E and the value of E is 0, toggle E's value. Otherwise, leave the state unchanged.

## P08-022

When the action is clicking button F, flip its value. If F is 0, set to 1; if 1, set to 0. All other cells remain unchanged.

## P08-023

Clicking button G flips its own state regardless of its original value and leaves all other cells unchanged. This rule applies specifically to button G, which has the glyph g2. The flip operation toggles the value of G, while H and other cells remain unaffected. The rule is consistent across all observed examples and counterexamples, as flipping G alone matches the recorded outcomes in cross_feedback, where H's state remains unchanged in all cases.

## P08-024

When the action is clicking a cell with glyph 'g3' (like H), the clicked cell is flipped, and the right neighbor (I) is set to 0. All other cells remain unchanged. This rule applies regardless of the clicked cell's value. The original condition requiring the clicked cell to be 0 was incorrect and contradicted by counterexamples where the cell was 1 but changes occurred. The rule's effect remains consistent across all 'g3' cell clicks, flipping the clicked cell and setting the right neighbor to 0, irrespective of the original value.

## P08-025

When action is H, toggle its value regardless of its prior state. This rule applies to glyph g3 and matches transitions where H flips between 0 and 1 without affecting other cells. The previous rule incorrectly assumed H=0 required toggling while H=1 required no change, but counterexamples show H=1 also toggles to 0. The correct condition is that clicking H always inverts its value, consistent with all observed transitions.

## P08-026

Clicking button I (glyph g1) toggles its value. Other cells remain unchanged. The rule applies when the clicked cell's value is 0 or 1, flipping it to the opposite state, and all other cells remain the same.
