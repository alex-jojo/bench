# L1 Skill Library

## P10-001

When clicking button A (glyph g3), the clicked cell toggles its value (0 becomes 1 and 1 becomes 0) regardless of its previous state. This rule is supported by positive examples where A was 1 before the action and flipped to 0, and by counterexamples where A was 0 before the action and flipped to 1. The condition is testable by checking the clicked cell's value before the action, with the effect being a direct toggle of the clicked cell. Other cases remain unobserved, but the rule applies universally to all states of the clicked cell.

## P10-002

When the clicked cell (C) is 1, clicking it flips itself and its left neighbor (B) from 1 to 0. This is inferred from transitions where the before state had C as 1, and the next state showed B and C changing from 1 to 0. The third transition's additional change to A may indicate a different condition or outlier, but the consistent pattern across two transitions supports this rule.

## P10-003

The action on B (glyph g1) flips the clicked cell's value regardless of its previous state. Positive examples show B=1 flipping to 0, while counterexamples reveal B=0 flipping to 1, contradicting the original claim of 'no changes' for 0. The revised rule aligns with all observed transitions, as flipping applies universally to B, whether it starts as 0 or 1. This condition is testable by checking the cell's state before the action and observing a direct flip, with no neighbor modifications.

## P10-004

When a g3 button is clicked and its value is 1, it flips to 0. This rule applies to the observed transitions where clicking C (glyph g3) changes its state from 1 to 0, with no effect on neighboring cells, as the stencil is 'self' and only the clicked cell is updated.

## P10-005

Clicking button D (glyph g1) flips its own state from 0 to 1 or 1 to 0, with no effect on neighboring cells. This is inferred from transitions where the 'before' state's 4th position (D) was 1, and the 'next_state' had it flipped to 0, while all other positions remained unchanged. The rule applies unconditionally to any cell with glyph g1 when clicked, flipping only the clicked cell's value. The lack of examples with D initially 0 makes this a tentative conclusion, but the observed data consistently supports this behavior for g1.

## P10-006

When a g2 button is clicked, the clicked cell is flipped. If the clicked cell was 1 before the click, its right neighbor is also flipped. This condition applies regardless of the neighbor's initial state. The rule depends on the clicked cell's value: flipping itself always, and flipping the right neighbor only if the clicked cell was 1. This explains both the positive examples (where E=1 triggers F's flip) and counterexamples (where E=0 does not trigger F's flip).

## P10-007

Clicking button E (glyph g2) flips its value from 1 to 0 when the clicked cell is 1, with no changes to neighboring cells. This applies unconditionally to the observed transitions where E's state was 1 in the before state, resulting in a state_diff that only alters the clicked cell's value.

## P10-008

When the action 'F' (glyph g2) is clicked and its value is 1, it flips to 0, with no changes to other cells. The condition is that the clicked cell is 1, and the effect is to flip it to 0 while keeping all other cells unchanged.

## P10-009

Clicking button G (glyph g2) when its value is 1 and its right neighbor H is 0 flips both G and H. This condition aligns with in_bucket examples where G=1 and H=0, resulting in both cells toggling. Counterexamples where G=1 but H=1 show only G flips, and cases where G=0 (e.g., in cross_feedback) are unobserved and remain uncertain. The rule depends on both the clicked cell's value and the neighbor's state, as the effect varies based on their combination.

## P10-010

When clicking a g2 button (like G), if the clicked cell is 1, it flips to 0. The next state is computed by toggling the clicked cell's value from 1 to 0 while leaving all other cells unchanged. This rule applies unconditionally when the clicked g2 cell is in state 1, as observed in both transitions where the clicked cell (position 6) changed from 1 to 0 with no other modifications.

## P10-011

When the action is I (glyph g3), if the clicked cell (I) is 1, flip the clicked cell and its left neighbor (H). This is determined by observing that in all provided transitions, clicking I when it is 1 results in flipping both I and H (positions 8 and 7, respectively), while other cells remain unchanged. The condition is testable by checking the value of the clicked cell before the action, and the effect is computed by simultaneously flipping the specified cells based on their original values.

## P10-012

When the action is H (glyph g1), flip the clicked cell regardless of its value (0→1 or 1→0) and leave all other cells unchanged. The condition is that the clicked cell is either 0 or 1, and the effect is to invert its value while preserving others. Counterexamples where H was 0 and flipped to 1 confirm this rule, contradicting the original hypothesis that only 1→0 was allowed. The revised rule aligns with both the original examples (1→0) and counterexamples (0→1), resolving the discrepancy.

## P10-013

When the action is clicking a button with glyph g3 (like I), if the clicked cell's value is 1, flip it to 0 while leaving all other cells unchanged. This rule applies because all observed transitions show the 8th position (cell I) changes from 1 to 0 when clicked, with no other state modifications, indicating a self-only stencil and a condition that the clicked cell must be 1 before the action.

## P10-014

When clicking button A (glyph g3) and the clicked cell is 0, the action flips the clicked cell to 1 and leaves all other cells unchanged. This is determined by observing that in all provided transitions, the before state has A as 0, and the next_state only changes A to 1 without affecting neighboring cells, indicating a self-only stencil with no neighbor updates.

## P10-015

When the action is C (glyph g3) and the clicked cell is 0, flip the clicked cell and its left neighbor (B). This rule applies because all observed transitions involve clicking C when it was 0, resulting in the self and left neighbor (B) being flipped to 1, while other cells remain unchanged. The condition is testable by checking the clicked cell's value before the action, and the effect is computed by flipping the specified neighbors using the original board state.

## P10-016

When clicking button B (glyph g1), if the clicked cell is 0, flip it to 1 and leave all other cells unchanged. This rule is tentative as all observed transitions involve the clicked cell being 0, and no neighbor changes are evident in the provided examples.

## P10-017

When a g3 button is clicked and its value is 0, it flips to 1 with no effect on neighbors. The condition is the clicked cell being 0, and the update applies only to the clicked cell itself, leaving all other cells unchanged.

## P10-018

When the action is D (glyph g1) and the clicked cell is 0, flipping it to 1 produces the observed effect. All provided transitions confirm that clicking D changes its own value from 0 to 1 without affecting other cells, suggesting a rule where the condition is the clicked cell being 0, and the effect is a self-flip to 1. Since no transitions show D being 1 before the action, this rule applies only when the cell is 0, with other cases remaining untested.

## P10-019

When the action E (glyph g2) is clicked, if the clicked cell is 0, it flips to 1 and no other cells are changed. This is inferred from transitions where the before state had E as 0, and the next_state showed only E flipping to 1, with all other cells unchanged. The condition is testable by checking if the clicked cell (E) is 0 in the before state. Other cases (e.g., clicking E when it is 1) are not covered by the provided examples and remain open.

## P10-020

When the action is clicking button F (glyph g2) and the clicked cell is 0, flip it to 1, leaving all other cells unchanged. This is inferred from the observed transitions where F's state changes from 0 to 1 without affecting neighbors, indicating a direct self-flip rule for g2 when the cell is 0.

## P10-021

When the g2 button (G) is clicked and its value is 0, flip the clicked cell (G) and its right neighbor (H). This rule holds for cases where G=0 and H=1 in the before state, as seen in consistent transitions where H flips (e.g., 1→0). Counterexamples show failures when G=0 and H=0, where H remains 0 instead of flipping. These discrepancies suggest the rule may require H's original value as a condition, but the data does not consistently support this. The rule is supported by some examples but requires further validation to confirm its universality.

## P10-022

Clicking button G (glyph g2) when its value is 0 flips it to 1 and toggles the right neighbor (H) if H was 1. The condition is that G is 0, with the effect: G flips (0→1), and H flips (1→0) if H was 1, otherwise unchanged. This explains both consistent cases (where H was 0 and unchanged) and counterexamples (where H was 1 and flipped). The rule depends on the neighbor's original value, not just the clicked cell's state.

## P10-023

When the action is I (glyph g3), if the clicked cell (I) is 0, flip the clicked cell and its left neighbor (H). This rule applies when the before state has I as 0, causing both H and I to change from 0 to 1, as observed in all transitions.

## P10-024

Clicking button H (glyph g1) flips its cell's value (0↔1) regardless of its previous state. The transition applies whenever H is clicked, producing a state where only the clicked cell toggles between 0 and 1 while all other cells remain unchanged. This corrects the original claim, which incorrectly restricted flipping to only when the cell was 0. Counterexamples showed H flipping from 1→0 when clicked, demonstrating the rule applies to both 0→1 and 1→0 transitions.

## P10-025

When the action is clicking a button with glyph g3, the rule applies only if the clicked cell's value is 0. The effect is to flip the clicked cell's value from 0 to 1, leaving all other cells unchanged. This is supported by the in_bucket example where cell I (value 0) flipped to 1. However, cross_feedback reveals counterexamples where clicking a g3 cell with value 1 caused unintended changes (e.g., flipping to 0 or altering neighbors), contradicting the rule. These cases fall outside the skill's stated condition (which applies only when the cell is 0), leaving the behavior for 1-valued g3 clicks unobserved and uncertain.
