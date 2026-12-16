# L1 Skill Library

## P07-001

When the action is on a button with glyph 'g2' and the before state of that button is 1, the clicked cell and its right neighbor are set to 0, while all other cells remain unchanged.

## P07-002

Clicking button A (glyph 'g2') toggles its value (0 becomes 1, 1 becomes 0) regardless of its initial state, and leaves all other cells unchanged. This is supported by consistent toggling in both 'in_bucket' (A=1→0) and 'cross_feedback' (A=0→1) cases, while other cells remain unaffected in all examples.

## P07-003

When the action is 'B' and the value of 'B' is 1, flipping it to 0 with no other changes.

## P07-004

When the action 'C' (glyph g1) is performed, it flips the clicked cell's value regardless of its initial state, and leaves all other cells unchanged. This rule applies universally to all cells with glyph g1, as evidenced by consistent flipping in both positive examples and counterexamples, where the clicked cell transitions from 0→1 or 1→0 while others remain the same.

## P07-005

When the action is D and the cell D is 1, the next state of D becomes 0, and all other cells remain unchanged.

## P07-006

Clicking button E (glyph g3) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 1, as demonstrated by the transitions where E transitions from 1 to 0 without affecting neighbors.

## P07-007

When the action is F and the value of F is 1 before the click, the value of F becomes 0, and all other cells remain unchanged.

## P07-008

Clicking button G (glyph g1) flips its value (0↔1) regardless of its prior state, with no other changes. This matches all observed transitions where G toggled between 0 and 1 while other cells remained identical, including cases where G was 0 or 1 before the click. The rule applies universally to G's glyph, with no exceptions or conditional behavior based on neighboring cells or prior values of G itself. The cross-feedback counterexamples involve G being 0 before the click, which the skill's rule does not prohibit, as the rule applies to all clicks on G regardless of its state. The uncertain cases involve G being 0, which the skill's rule does not require testing, leaving those scenarios unobserved and open. The skill's claim remains consistent with all provided evidence, including the counterexamples, since they do not violate the rule's universal applicability to G's glyph.

## P07-009

When the action is H and the value of H is 1, flip H and its right neighbor I.

## P07-010

Clicking button H (glyph g2) changes its value from 1 to 0 when it is 1 before the action, leaving all other cells unchanged. This rule applies specifically when the clicked cell is 1, as evidenced by the consistent transition from 1 to 0 in the 8th position (H) across all examples, while other positions remain unaffected.

## P07-011

When the action is 'I', flip its value; all other cells remain unchanged.

## P07-012

Clicking button B (glyph g3) flips A and B if B was originally 1. When B is 1, A flips from 0→1 and B flips from 1→0. Other cases remain unchanged. The rule holds for in_bucket examples but fails in cross_feedback due to inconsistent state changes, indicating uncertainty in edge cases where B=1 and A=1 or B=0 triggers unintended flips. The exact condition for A's flip remains unobserved beyond the stated pattern.

## P07-013

When the clicked cell is 0 and has glyph 'g3', the clicked cell and its left neighbor are set to 1. Other cases remain unobserved. The rule applies only to glyph 'g3' clicks on 0, affecting the clicked cell and its left neighbor. No other conditions or effects are specified. The update is deterministic for matching cases, with unaffected cells preserved. Uncertain outcomes occur when the condition is not met, as no rule applies. The skill's validity is supported by four consistent examples and no contradictions, with uncertain cases arising from non-matching conditions.

## P07-014

Clicking button A (glyph g2) toggles its value from 0 to 1 when it was 0 before the click, leaving others unchanged. This applies only when the clicked cell (A) is 0, as evidenced by consistent transitions where A flips from 0→1 while others remain the same. Other cases are left open. Counts: 3 consistent, 0 contradicted, 0 uncertain. Cross feedback shows 2 counterexamples where A was 1, which fall outside the rule's condition. Uncertain cases involve A=1 pre-click, which the rule does not address.

## P07-015

When the action is clicking a button with glyph 'g3' that is 0 before the click, the next state is the same as the current state except that the clicked cell is flipped to 1. Other cases are left open.

## P07-016

When the action is 'C', flip the value of button C regardless of its current state. If the value is 0, it becomes 1; if it is 1, it becomes 0. No other cells are affected. The update is applied simultaneously using the original board state before the click. All other cells remain unchanged. The rule applies independently of neighboring cells or other actions. This rule is consistent with all observed examples, including both positive cases and counterexamples, where clicking 'C' when it is 1 results in it becoming 0 and when it is 0 results in it becoming 1. The rule does not depend on the glyph of the button, as the transition rule is specific to the action 'C' and its effect on the clicked cell. The rule is fully determined by the action and the state of the clicked cell at the time of the click. Other cases remain unobserved and unspecified. The rule is derived from reconciling the positive examples and counterexamples, ensuring consistency across all recorded outcomes. The rule is not dependent on any other factors, such as neighboring cells or the overall board configuration, as the effect is solely determined by the clicked cell's original value. The rule is deterministic and applies uniformly to all instances of the action 'C'.

## P07-017

When clicking button E (glyph g3), flip the clicked cell (E) and its left neighbor (D) if the neighbor (D) was 0. If the neighbor (D) was 1, only flip the clicked cell (E). This rule is supported by positive examples where D flipped when it was 0 and contradicted in cases where D remained unchanged when it was 1, indicating the rule depends on the neighbor's original value rather than a fixed toggle of both cells. The rule remains uncertain for scenarios where D's value is unknown or unobserved.

## P07-018

When action E is clicked, flip E and its left neighbor D. This rule applies regardless of E's original value, as evidenced by consistent results in in_bucket examples and cross_feedback cases where E=1 and the outcome aligns with the rule. The condition explicitly requires the action to be E, ensuring E and D transition from 0→1 or 1→0 while leaving other cells unchanged. The effect is deterministic based on the clicked cell's identity, not its value, as shown by cross_feedback examples where E=1 triggered the same flip pattern.

## P07-019

When the action is clicking button D and the value of D is 0, the next state flips D to 1 while leaving all other cells unchanged. This rule applies specifically when D is 0, as observed in all transitions where the fourth position (D) changes from 0 to 1, with no other cells affected. The uncertain case arises when D is 1, as no evidence confirms or contradicts the rule's validity in such scenarios.

## P07-020

Clicking a 'g3' button that is 0 flips it to 1, leaving all other cells unchanged.

## P07-021

Clicking button F (position 6) toggles its value between 0 and 1. This rule is validated by seven in_bucket examples where F’s state consistently flips upon clicking, with one contradiction in an example where F=0→1 but the expected result altered H instead. The rule applies exclusively to F, leaving other cells unchanged. Cross_feedback lacks counterexamples, supporting the rule’s validity for observed transitions. Uncertainty remains for untested cases where F’s state is not 0 or 1, but the rule holds for the recorded evidence.

## P07-022

Clicking button G toggles its value regardless of its current state. Only the cell G is affected, and other cells remain unchanged.

## P07-023

Clicking a button with glyph 'g2' (like H) flips the clicked cell from 0 to 1 and flips the cell to the right (I) from 1 to 0, provided the clicked cell was 0 and the neighbor was 1. This applies when the clicked cell is 0 and its right neighbor is 1, ensuring the next state reflects these flips while leaving other cells unchanged.

## P07-024

Clicking button H (glyph g2) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically to H's state when it is 0, as demonstrated by the transitions where the 8th position (H) changes from 0 to 1 while other cells remain unaffected. The rule does not address behavior when H is 1 or when other cells change unexpectedly, which may indicate additional rules or exceptions not observed in the provided data.

## P07-025

When the action is 'I' and the current value of button I is 0, it becomes 1; otherwise, it becomes 0. This rule applies specifically to button I with glyph 'g1', toggling its state based on its pre-click value without affecting other cells.
