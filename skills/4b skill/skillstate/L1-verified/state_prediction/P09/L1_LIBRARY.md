# L1 Skill Library

## P09-001

Clicking a 'g2' glyph toggles the clicked cell's value. When the cell is 1, it becomes 0; when 0, it becomes 1. This rule applies to button A (glyph 'g2') and is confirmed by transitions where the first character (A) flips from 1 to 0 in all cases, consistent with the glyph's effect.

## P09-002

Clicking button B (glyph g3) flips its value regardless of its initial state (0→1 or 1→0), with no changes to other cells. This rule accounts for all observed cases, including counterexamples where B transitions from 0→1, which contradicts the original hypothesis that flipping only occurs when B=1. The skill is revised to reflect the consistent behavior of B's value being inverted upon click, while other cells remain unaffected.

## P09-003

When the action is D (glyph g1) and the clicked cell is 1, the clicked cell flips to 0, and its right (E) and right_right (F) neighbors are set to 0 based on the neighbor_table entry for (1,1).

## P09-004

When the action is 'D' (glyph 'g1') and the clicked cell is 1, flip the cell and its right neighbor (E). The lower neighbor (G) is flipped only if it was 1 before the action.

## P09-005

When the action is 'D' (glyph 'g1'), the clicked cell (D) is flipped (0→1 or 1→0), and its neighbors (E and G) are explicitly set to 0 regardless of their original values. This rule applies independently of the clicked cell's initial state or other board conditions. The effect is determined solely by the glyph and action, not by the board's current state or remaining clicks.

## P09-006

Clicking button D (glyph g1) flips its value from 1 to 0 when the before state has the clicked cell as 1. The rule applies to glyph g1 with a self-stencil, changing only the clicked cell's value.

## P09-007

When clicking a cell with glyph 'g1' and original value 1, flip the clicked cell and its right neighbor. This rule applies to the action 'E' in the observed effect, where clicking 'E' (original value 1) changes 'E' and 'F' from 1 to 0. The rule is validated by the in_bucket example and contradicted by cross_feedback cases where the right neighbor does not flip as expected. The condition on 'before' is that the clicked cell has glyph 'g1' and original value 1, with the exact update flipping the clicked cell and its right neighbor. Other cases remain unobserved.

## P09-008

When the action is on a cell with glyph 'g1' and the clicked cell is 1, it flips to 0. The rule applies to the clicked cell only, with no changes to neighbors, based on the observed transitions where the 5th position (index 4) in the state changes from 1 to 0 when the before state is '111010001', '011110001', '010110000', and '010110101'.

## P09-009

When clicking a cell with glyph 'g2' that is currently '1', it flips to '0', and no neighbors are modified. This rule applies specifically to the action 'F' in the given state, where the cell's value transitions from 1 to 0 without affecting adjacent cells.

## P09-010

Clicking a cell with glyph 'g3' flips its value regardless of its current state. This rule applies universally to 'g3' cells, as evidenced by both positive examples and counterexamples where the cell's state before the click determines its flip.

## P09-011

Clicking a cell with glyph 'g3' toggles its value (0 becomes 1, 1 becomes 0). This rule is supported by 6 consistent cases and contradicted by 7 counterexamples where 'g3' cells with 0 values were flipped to 1. The original rule (0 remains 0) is invalid, as evidenced by the counterexamples. The correct condition is that 'g3' cells always toggle their value regardless of prior state.

## P09-012

Clicking button 'I' (glyph 'g1') always flips its value (0→1 or 1→0) regardless of its previous state. This rule is supported by all observed cases, including counterexamples where the cell was 0 before the click and flipped to 1. The initial hypothesis incorrectly restricted the rule to '1→0' flips, but the evidence shows a universal flip for 'g1' glyphs. The rule applies independently of the cell's original value, aligning with the public task guide's requirement to treat transitions as independent of goals or remaining clicks.

## P09-013

Clicking a 'g2' glyph cell flips its value (0→1 or 1→0) regardless of its initial state, while leaving other cells unchanged. This rule applies to 'A' as it transitions 0→1 in in_bucket examples and 1→0 in the counterexample, consistent with the flip mechanism described in the task guide.

## P09-014

When clicking a cell with glyph 'g2' and a value of 1, the cell and its left neighbor flip.

## P09-015

When the clicked cell has glyph 'g2', flip the clicked cell and its left neighbor regardless of its value. This rule applies to cells with the same glyph, and the effect is determined by the clicked cell's value and its immediate left neighbor's value using the neighbor_table_00_01_10_11.

## P09-016

Clicking button B toggles its value (0→1 or 1→0) regardless of its current state, with no changes to neighboring cells. This reconciles the original rule with counterexamples where B was 1 and flipped to 0. The glyph 'g3' on B triggers this toggle, confirmed by both positive examples (B=0→1) and counterexamples (B=1→0), aligning with the flip effect described in the task guide.

## P09-017

When clicking a cell with glyph 'g2' and the clicked cell's value is 1, the cell is flipped to 0, and its up and left neighbors are flipped. This rule applies strictly when the clicked cell is 1, with no exceptions for neighbor states or other glyphs.

## P09-018

When a button with glyph 'g2' is clicked, the clicked cell is always flipped. Its up neighbor is flipped if its original value is 0, and its left neighbor is flipped if its original value is 0. This rule applies regardless of the clicked cell's original value (0 or 1), ensuring consistency with in_bucket examples and resolving contradictions in cross_feedback where the clicked cell was 1 but flipped. Neighbors are updated based on their original state, not the clicked cell's value, aligning with observed outcomes in counterexamples.

## P09-019

When a button with glyph 'g2' is clicked, flip the clicked cell and its immediate left neighbor. This rule applies to all 'g2' buttons, toggling (0→1 or 1→0) the clicked cell and its direct left neighbor based on the original board state. The rule is revised to ensure only adjacent cells are affected, resolving counterexamples where non-adjacent cells were altered. Other cases remain unobserved.

## P09-020

When the glyph is 'g2' and the clicked cell is 0, it flips to 1. No neighbors are affected.

## P09-021

The rule applies when the clicked cell (D) is of glyph 'g1'. Clicking 'g1' flips the cell and sets its right (E) and down (G) neighbors to 0, regardless of the cell's value. This condition separates valid cases (g1) from invalid ones (other glyphs), ensuring unaffected values remain unchanged. The rule is strictly triggered by the glyph 'g1', with no exceptions, as verified by in_bucket examples and cross_feedback counterexamples.

## P09-022

Clicking button D (glyph g1) flips its value regardless of initial state and sets its right neighbor (E) to 0, based on the (clicked, neighbor) pair in neighbor_table. The rule applies universally for glyph g1 and 'right' stencil, overriding the initial claim that it only triggers when the clicked cell is 0. This is confirmed by cross-feedback counterexamples where D was 1 but still flipped to 0 and E to 0, aligning with the neighbor_table's (1,1)→0 entry.

## P09-023

When a cell with glyph g1 is clicked and its original value is 0, the clicked cell flips from 0 to 1, and the cell directly below (if within bounds) flips from 1 to 0.

## P09-024

When the action is performed on a cell with glyph 'g1' and the cell's value is 0, it flips to 1. The next state matches the before state except the clicked cell is updated to 1, with no changes to neighbors.

## P09-025

When the action is E (glyph g1) and the clicked cell is 0, the cell flips to 1. Its lower (H) and right (F) neighbors flip from 1 to 0 if their original value was 1; otherwise, they remain unchanged. The rule is validated by consistent cases where H and F were 1 before the click, and contradicted by counterexamples where H or F were 0, as their values did not change. The rule depends on the original state of the clicked cell and its neighbors, not their post-click values.

## P09-026

Clicking button E (glyph g1) flips the cell itself (E) and affects its right neighbor (F) based on the original state of E and F. If E is 1 and F is 1, F becomes 0; if E is 0 and F is 1, F becomes 0; if E is 1 and F is 0, F becomes 1; if E is 0 and F is 0, F remains 0. This rule is derived from cross-feedback counterexamples, which show that F changes when E is clicked, contradicting the initial rule of no neighbor effects. The correct update preserves E’s flip but applies a neighbor rule based on original states.

## P09-027

When clicking a 'g2' glyph cell, the clicked cell and its left neighbor (E) flip states. This rule applies regardless of the clicked cell's initial value, as evidenced by the in_bucket examples and revised analysis of counterexamples, where the effect consistently occurs for 'g2' cells, even when the clicked cell is 0.

## P09-028

When the action is E (glyph g1), the clicked cell (E) flips based on its original value. The stencil 'down-left' (G) is updated according to neighbor_table[clicked_value][G_value]. If G was 1 and clicked_value is 0, G becomes 0; if G was 0, it remains 0. The stencil 'down-right' (H) is also updated according to neighbor_table[clicked_value][H_value]. If H was 1 and clicked_value is 0, H becomes 0; if H was 0, it remains 0. Other cells remain unchanged. This condition resolves discrepancies in counterexamples by explicitly including H in the stencil's effect, aligning with observed changes in cross_feedback cases where H was altered. The rule applies only to G and H, not other cells, ensuring consistency with both positive and counterexample data.

## P09-029

When the action is 'F' and the clicked cell (F) is 0, the next state flips F and its left neighbor (E) to 1. This rule applies based on the clicked cell's value before the action, with the effect determined by the original state of the clicked cell and its immediate left neighbor. The rule is consistent with the in_bucket examples but contradicted by cross_feedback cases where other cells (e.g., C) are altered, suggesting the rule may not fully account for all stencil effects. However, the in_bucket examples align with the rule's stated behavior, and the cross_feedback counterexamples may involve unobserved cases or additional stencil rules not specified here.

## P09-030

When the action is 'E' (glyph 'g1') and the cell's value is 0, it flips to 1. The rule applies to all g1 buttons, where clicking a 0-cell toggles it to 1 without affecting neighbors, based on the original state.

## P09-031

Clicking a cell with glyph 'g2' when it is 0 flips it to 1, with no changes to neighbors. This rule applies when the action targets a 'g2' glyph cell in state 0, producing a state_diff where only the clicked cell changes from 0 to 1.

## P09-032

Clicking a button with glyph 'g3' flips its own value. When the action is 'G' (glyph 'g3'), the cell's state is toggled (0→1 or 1→0) independently of neighbors, as observed in all transitions where the 6th position (G) changes while others remain unchanged.

## P09-033

Clicking button H (glyph g3) when it is 0 before the action changes it to 1. No neighbors are affected, as all transitions show only H changing from 0 to 1, with no other cells modified in the observed effects.

## P09-034

Clicking a button with glyph 'g1' toggles its value. When the glyph is 'g1', the cell's state flips (0→1 or 1→0) independently of neighbors, as all transitions in the observed effect only modify the clicked cell's value.
