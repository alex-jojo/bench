# L1 Skill Library

## P04-001

Clicking button A (glyph g3) flips its value regardless of its prior state, and leaves all other cells unchanged.

## P04-002

Clicking button B (glyph g2) when its value is 1 changes B and C to 0, leaving other cells unchanged.

## P04-003

When the action is clicking button B (glyph g2) and the clicked cell is 1, it flips the clicked cell to 0 and toggles the right neighbor (C). Other cases are left open.

## P04-004

Clicking a g3 button that is 0 flips it to 1 and flips its left neighbor to 0.

## P04-005

When clicking button E (glyph g3), flip cells D, E, and F regardless of their values. If the clicked cell is 1, additionally flip cell F. If the clicked cell is 0, flip cells D and E only. The rule applies to all glyphs g3, and other cells remain unchanged. The effect depends on the clicked cell's original value and the neighbor's original value. For each neighbor, the new value is determined by the neighbor_table_00_01_10_11 based on (clicked, neighbor) pairs. The update is applied simultaneously using the original board state. The rule separates consistent cases from contradicted ones by checking the clicked cell's value and the neighbor's value before the click. The prediction in the fourth example was incorrect, and the expected result is correct. The revised rule accounts for this by including F in the flip when the clicked cell is 1. Other cases remain uncertain. The skill is adjusted to match the expected result in the fourth example while maintaining consistency with the other positive examples. The rule is validated against the provided examples, and the contradiction is resolved by incorporating the additional flip of F when the clicked cell is 1. The final rule ensures that the expected result is achieved by considering both the clicked cell's value and the neighbor's value before the click. The skill is now consistent with the evidence, and the rule is applied to all glyphs g3. The revised rule is supported by the positive examples and addresses the contradiction in the fourth example. The skill is corrected to reflect the accurate update based on the evidence provided.

## P04-006

When clicking button E (glyph g3) and the clicked cell's value is 0, the next state flips the clicked cell (E) and its left neighbor (D). This rule applies exclusively when the clicked cell is 0; other cases remain unobserved.

## P04-007

When the action is D (glyph g1) and the clicked cell is 1, it becomes 0. Otherwise, the cell remains unchanged. This rule applies specifically to the clicked cell D, flipping its value from 1 to 0 when activated, with no changes to other cells.

## P04-008

Clicking button F (glyph g2) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies exclusively when the clicked cell is F and its original value is 1, as evidenced by consistent transitions where F changes from 1 to 0 while other cells remain unchanged. Counterexamples involving F=0 before the click do not contradict the rule, as the condition (F=1) is not met. The rule remains valid for all observed cases where F=1, with no contradictions or uncertainties in its application.

## P04-009

When the action is clicking a g1 cell (like G), it toggles its value (0 becomes 1, 1 becomes 0). All other cells remain unchanged.

## P04-010

When the action is H and the value of H is 1, flipping H and I to 0; otherwise, no change.

## P04-011

Clicking button H flips its value and the value of button I regardless of their current state.

## P04-012

Clicking button I (glyph g1) toggles its value regardless of its previous state, leaving other cells unchanged. This rule applies when the clicked cell is I, and the update flips its value from 0 to 1 or 1 to 0, while preserving other cells.

## P04-013

Clicking button A (glyph g3) flips its value regardless of its prior state, with no effect on other cells. This rule is supported by consistent transitions in both positive examples (flipping 0→1) and counterexamples (flipping 1→0), demonstrating that the flip occurs irrespective of the clicked cell's initial value. The original restriction to '0→1' was incorrect, as evidenced by counterexamples where the cell was 1 before the click. The rule applies universally to glyph g3, with no exceptions or additional conditions.

## P04-014

Clicking a g2 cell with value 0 flips the cell to 1 and toggles the right neighbor's value.

## P04-015

When the action is clicking button C and its value is 1, flip the cell itself and the cell to the left (B).

## P04-016

When the action 'B' is performed, the clicked cell (B) and its right neighbor (C) are flipped (0 becomes 1 and 1 becomes 0) based on the original board state before the click. This rule applies universally regardless of the clicked cell's value, ensuring both B and C are updated simultaneously.

## P04-017

When a cell with glyph g3 is clicked, it flips itself and its left neighbor. The flip is a standard toggle (0→1, 1→0). This rule applies only to cells with glyph g3, and unaffected cells retain their original values. The update for the clicked cell and its left neighbor depends on their original values before the click, with both cells being flipped simultaneously using the original board state. The rule is consistent with in_bucket examples but contradicted by cross_feedback cases where the left neighbor's value does not match the predicted outcome, indicating potential exceptions or additional factors not captured by the current rule.

## P04-018

When the action is E and the cell E is 1, flip the cell E and its left neighbor D.

## P04-019

When clicking button E with a value of 0, flip the cell itself and its left neighbor D.

## P04-020

When the action is D, the next state of D is flipped (0 becomes 1 and 1 becomes 0), and all other cells remain unchanged.

## P04-021

Clicking button F (glyph g2) toggles its value regardless of its current state, affecting only itself. Other cells remain unchanged. The rule applies universally to F's state, with no conditional dependency on its prior value. The initial claim that the rule applies only when F is 0 is incorrect, as counterexamples show F toggles from 1 to 0 when clicked, contradicting that condition. The correct update is a direct toggle of F's value, independent of its state, while preserving all other cells unchanged. The skill's original condition was flawed, and the revised rule aligns with both positive examples and counterexamples by removing the state-dependent constraint on F's value before the click.

## P04-022

When the action is 'G' and the cell G is 0, flip G to 1 and leave all other cells unchanged.

## P04-023

When the action is H (glyph g2), the next state is computed by flipping the clicked cell (H) and its right neighbor (I).

## P04-024

Clicking button H (glyph g2) when its value is 0 flips the clicked cell and its right neighbor. This rule applies when the action is H and the before state of H is 0, leading to the specific changes observed in the effect.

## P04-025

When the action is 'I' and the current value of button I is 0, the next state sets I to 1 while leaving all other cells unchanged. This rule applies specifically to the case where the clicked cell (I) is 0, and other scenarios are left open.
