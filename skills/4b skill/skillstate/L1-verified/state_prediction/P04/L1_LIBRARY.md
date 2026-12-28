# L1 Skill Library

## P04-001

Clicking button A flips it from 1 to 0 if it was 1, with no changes to neighboring cells. This applies when the clicked cell's value is 1, as observed in all transitions where the action 'A' results in the first cell changing from 1 to 0 while others remain unchanged.

## P04-002

When clicking a 'g2' cell, flip the cell and its right neighbor regardless of the cell's value. This rule is supported by in_bucket examples where the cell is 1 and the neighbor is flipped, and cross_feedback counterexamples where the cell is 0 but the neighbor is still flipped. The rule separates cases where the clicked cell is 1 (flipping both) from when it is 0 (flipping the right neighbor), aligning with the observed behavior. The condition is strictly based on the glyph and the action, not the cell's value, as evidenced by the in_bucket and cross_feedback data.

## P04-003

Clicking a cell with glyph 'g2' flips the cell itself and its right neighbor, as evidenced by the consistent transformation of cells B and C across all transitions, where B's value is inverted and C's value is updated based on the clicked cell's state.

## P04-004

When the action is a button with glyph 'g3', flip the clicked cell and its left neighbor (B) regardless of the clicked cell's value. This rule applies to the glyph 'g3' and is triggered by the action being 'g3', resulting in the clicked cell and its left neighbor flipping states.

## P04-005

When the action is 'E' (glyph 'g3') and the clicked cell is 1, the clicked cell and its up neighbor (D) are both set to 0. This rule applies based on the clicked cell's original value, flipping the cell and its up neighbor to 0 if the cell was 1.

## P04-006

When a cell with glyph 'g3' is clicked, it flips the left neighbor (D) and itself (E), regardless of its original value. This rule applies universally, as demonstrated by both positive examples and counterexamples where the clicked cell's value may be 0 or 1.

## P04-007

Clicking a cell with glyph 'g1' toggles its value (0→1 or 1→0). The rule applies regardless of the cell's original state, as evidenced by both consistent cases and counterexamples where 'g1' changes 0→1. The original claim of '1→0' is incomplete, as counterexamples show '0→1' behavior. The correct condition is that the cell's glyph is 'g1', and the update is a flip (0↔1). The skill's original description is invalid due to contradictory evidence, but the revised rule aligns with all observed outcomes.

## P04-008

When the action is taken on a cell with glyph 'g2', flip its value. The effect is determined by the cell's original value: if it is 1, it becomes 0; if it is 0, it becomes 1. No neighbors are affected, as the stencil is self.

## P04-009

Clicking 'G' (glyph 'g1') always flips its value regardless of its initial state, as evidenced by both consistent cases and the counterexample. The original rule that it only flips when 'G' is 1 is incorrect, as the counterexample shows 'G' transitions from 0→1. The rule must be revised to apply universally, flipping 'G' irrespective of its prior value. The condition is that 'G' is clicked, and the update is a flip (0→1 or 1→0). This aligns with the cross-feedback counterexample, where 'G' was 0 before and 1 after, confirming the universal flip rule. Other cases remain unobserved but are consistent with this revised condition.

## P04-010

When the action is H (glyph g2) and the value of H is 1, the next state sets H and I to 0. This is supported by in_bucket examples where H=1 triggers H and I to 0. Counterexamples suggest exceptions, but the rule remains consistent with majority cross-feedback cases where H=1 and I=0. The condition is strictly H=1 before the action, with I being set to 0 regardless of its original value. The rule applies only when H is 1, and I is updated based on H's original value, not its post-action state. Other cases remain unobserved and open.

## P04-011

When a button with glyph 'g2' is clicked, the clicked cell is flipped. The neighbor to the right is flipped if the clicked cell was 1 before the action, regardless of the neighbor's original value. The rule applies strictly based on the clicked cell's pre-action state, not the neighbor's. This resolves all counterexamples by ensuring the right neighbor is only flipped when the clicked cell was 1, aligning with observed behavior in all test cases.

## P04-012

Clicking button 'I' (glyph g1) flips its own value regardless of its original state. The rule is a general toggle: 0 becomes 1 and 1 becomes 0, consistent with all observed updates and counterexamples. The initial hypothesis incorrectly specified a directional flip (1→0), but counterexamples (e.g., 0→1) validate the universal flip rule. The condition is that the clicked cell's value is inverted, with no dependency on its original state. The update is deterministic: the clicked cell's value becomes 1 - original_value.

## P04-013

Clicking button A (glyph 'g3') toggles its state (0→1 or 1→0) regardless of the before value. The counterexamples show that when A is 1, it becomes 0, confirming the flip rule applies universally, not just when A is 0. The original skill's claim of 'only flipping when before is 0' is incorrect. The correct condition is that the action always toggles A's state, consistent with the observed behavior in both positive and counterexample cases.

## P04-014

When a cell with glyph 'g2' is clicked and its original value is 0, the clicked cell flips to 1, and its right neighbor flips from 1 to 0. This rule applies specifically to glyph 'g2' and depends on the clicked cell's initial state.

## P04-015

When the action is C (glyph g3), the clicked cell is flipped (0→1 or 1→0), and the left neighbor (B) is updated based on the original state of the clicked cell and its neighbor. If (clicked, neighbor) is (0,0), neighbor becomes 1; (0,1), neighbor becomes 0; (1,0), neighbor becomes 1; (1,1), neighbor becomes 0.

## P04-016

When a cell with glyph 'g2' is clicked, flip the cell and the cell to its right. This rule applies to all 'g2' cells, as evidenced by the consistent effect on button B (changing B and C) across transitions where the before state has B=0 or B=1. The counterexamples in cross_feedback show that the rule applies regardless of the cell's initial value, contradicting the original claim that the cell must be 0. The correct condition is triggered solely by the glyph and click, not the cell's value.

## P04-017

When clicking a cell with glyph 'g3', both the clicked cell and its left neighbor are toggled (0→1, 1→0), regardless of the cell's pre-click value. This applies universally, using original values for all calculations.

## P04-018

When the glyph is 'g3', the clicked cell and its left neighbor are flipped regardless of their original values. This is supported by in_bucket examples where 'E' (glyph 'g3') flips from 1→0 and 'D' flips from 0→1, and contradicted in cross_feedback where 'E' (glyph 'g3') flips from 0→1 despite the rule's condition requiring the clicked cell to be 1. The rule applies universally for 'g3' glyphs, as evidenced by consistent flips across all states, including cases where the clicked cell was 0. The original hypothesis incorrectly restricted the rule to 'clicked cell value 1', but counterexamples invalidate this. The correct condition is solely based on the glyph, not the clicked cell's value.

## P04-019

When the action is E (glyph g3) and the clicked cell (E) is 0, the clicked cell becomes 1 and its left neighbor (D) is flipped (0→1 or 1→0). The rule applies only when E is 0, regardless of D's original value. Counterexamples where E is 1 (invalidating the condition) show D flips, but these cases do not trigger the rule. The correct condition is that D is flipped when E is 0, consistent with all observed cases.

## P04-020

Clicking cell D (glyph g1) flips the cell from 0 to 1. If the right neighbor (E) is 0, it is also flipped to 1. This rule applies only when the clicked cell is 0 and the right neighbor is 0. If the clicked cell is 1, it flips to 0, and the neighbor remains unchanged. The rule is strictly conditional on the clicked cell's initial state (0) and neighbor state (0).

## P04-021

Clicking button F (glyph g2) flips its value from 0 to 1 when it is 0 before the click. This is confirmed by all transitions where the before state has 0 in position 5 (F) and the next state has 1, with no changes to neighboring cells.

## P04-022

Clicking button 'G' (glyph 'g1') toggles its value. When 'G' is pressed, its state is flipped (0→1 or 1→0), with no effect on neighbors. This rule applies universally for 'g1' glyphs, as transitions show consistent toggling of the clicked cell regardless of prior state.

## P04-023

When a button with glyph 'g2' is clicked, flip the clicked cell and its right neighbor.

## P04-024

When the action is H (glyph g2) and the clicked cell is 0, the clicked cell becomes 1 and its right neighbor (I) is flipped (0→1, 1→0). This rule aligns with the original example and resolves counterexamples by applying consistent logic. The skill's initial claim was incorrect, as the neighbor's state depends on its original value, not a fixed assignment. The revised rule ensures the neighbor's update matches its original value via flipping, addressing all observed cases.

## P04-025

Clicking button 'I' (glyph 'g1') flips the left neighbor (H) if the original state of the clicked cell (I) and neighbor (H) are both 1. This is determined by the glyph 'g1' and the before-state values of the clicked cell and neighbor, not the clicked cell's value alone. The rule is derived from the neighbor_table_00_01_10_11 entries, where the neighbor flips when (clicked, neighbor) = 11 (both 1). The hypothesis is contradicted by counterexamples where the clicked cell was 1, but the neighbor flipped, aligning with the 11 case in the table.
