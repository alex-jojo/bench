# L1 Skill Library

## P03-001

Clicking button A (glyph g2) flips its value regardless of its current state, leaving all other cells unchanged.

## P03-002

When the clicked cell is a g1 glyph with value 1, flip the clicked cell, its right neighbor, and its down neighbor. If the clicked cell is 0, no change occurs. Other glyphs follow different rules.

## P03-003

When the action is clicking a button with glyph 'g1', the next state is computed by toggling the clicked cell. If the clicked cell was 1, toggle its right and down neighbors. If the clicked cell was 0, no neighbors are toggled. The clicked cell's value is flipped, and the right and down neighbors are flipped only if the clicked cell was 1. Other cells remain unchanged.

## P03-004

When the action is to click a cell with glyph 'g2', flip the clicked cell. If the clicked cell was 1 before the click, also flip its left neighbor. All other cells remain unchanged.}{"counts":{"consistent":4,"contradicted":0,"unknown":0},"in_bucket":[{"before":"011101101","action":"C","prediction":"000101101","expected":"000101101"},{"before":"111011001","action":"C","prediction":"100011001","expected":"100011001"},{"before":"111011100","action":"C","prediction":"100011100","expected":"100011100"}],"cross_counts":{"counterexample":0,"no_counterexample":4,"uncertain":0},"cross_feedback":[{"before":"010101110","action":"C","next_state":"011101110","verdict":"no_counterexample","claim":"When the action is to click a cell with glyph 'g2', flip the clicked cell. If the clicked cell was 1 before the click, also flip its left neighbor. All other cells remain unchanged.","reason":"Clicked 'C' (g2) was 0, so only flipped to 1. Left neighbor 'B' (0) remains unchanged. Rule matches."},{"before":"110000101","action":"C","next_state":"111000101","verdict":"no_counterexample","claim":"When the action is to click a cell with glyph 'g2', flip the clicked cell. If the clicked cell was 1 before the click, also flip its left neighbor. All other cells remain unchanged.","reason":"Clicked 'C' (g2) was 0, so only flipped to 1. Left neighbor 'B' (0) remains unchanged. Rule matches."},{"before":"010101101","action":"C","next_state":"011101101","verdict":"no_counterexample","claim":"When the action is to click a cell with glyph 'g2', flip the clicked cell. If the clicked cell was 1 before the click, also flip its left neighbor. All other cells remain unchanged.","reason":"Clicked 'C' (g2) was 0, so only flipped to 1. Left neighbor 'B' (0) remains unchanged. Rule matches."},{"before":"000010110","action":"C","next_state":"001010110","verdict":"no_counterexample","claim":"When the action is to click a cell with glyph 'g2', flip the clicked cell. If the clicked cell was 1 before the click, also flip its left neighbor. All other cells remain unchanged.","reason":"Clicked 'C' (g2) was 0, so only flipped to 1. Left neighbor 'B' (0) remains unchanged. Rule matches."}]}]}

## P03-005

Clicking button B toggles itself, the cell to the right (C), and the cell below (E) if B is 1 and C is 0.

## P03-006

When the action is B (glyph g1), flip the clicked cell. If the clicked cell was 1, toggle the right and down neighbors. Otherwise, leave the state unchanged.

## P03-007

When the clicked cell is F (glyph g2), the clicked cell flips. If its value was 1, its left (E) and up (C) neighbors are flipped. Other cases remain unchanged.

## P03-008

When the action is performed on a cell with glyph 'g2' and its value is 1, the clicked cell flips, the cell above flips, and the cell to the left flips. This rule applies only when the clicked cell is 1 and the glyph is 'g2', ensuring the exact changes observed in the effect.

## P03-009

Clicking button D (glyph g3) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies exclusively to D when it is 1, as evidenced by consistent transitions where only D's state changes from 1 to 0 while other cells remain unaffected. The rule does not specify behavior when D is 0, and cases where D is 0 are not counterexamples because the condition (D=1) is not met.

## P03-010

When the action is clicking button E (position 4) and its value is 1, it flips to 0; all other cells remain unchanged.

## P03-011

Clicking button G (glyph g3) flips its value regardless of its prior state. This rule applies universally to all clicks on G, changing 0 to 1 and 1 to 0 without exception. All other cells remain unaffected by this action. The update is deterministic and independent of neighboring cells or other factors. The rule holds for both in_bucket and cross_feedback examples, resolving previous contradictions by eliminating conditional dependencies on the clicked cell's initial value.

## P03-012

When the action is H, if the current state of H is 1, flip H and I. If H is 0, flip I only. Otherwise, leave unchanged. The update applies to H and I based on H's original value and I's original value, using the neighbor_table_00_01_10_11 for (clicked, neighbor) pairs. The rule separates cases where H is 1 (flips H and I) or 0 (flips I) from other scenarios where no change occurs. This condition aligns with in_bucket examples and avoids contradictions in cross_feedback by explicitly defining the dependency on H's state, not just H and I's values together. Uncertainty remains for cases where H is 1 but I's value is not 0 or 1, or when other neighbors are involved. The exact update is determined by the neighbor_table based on the original values of H and I, ensuring simultaneous application of changes without chaining.

## P03-013

When the action is H and the before state has H as 1 and I as 0, flipping H and I results in H becoming 0 and I becoming 1, with all other cells unchanged. This rule applies only when the condition on the before state is met, otherwise the effect is not guaranteed.

## P03-014

Clicking button I (glyph 'g1') flips its value regardless of its current state. This rule applies specifically to the 'g1' glyph; other cases are left open. The counterexamples demonstrate that flipping occurs even when the clicked cell is 0, contradicting the original claim that flipping only happens when the value is 1. The revised rule accounts for both 0 and 1 states, ensuring consistency with all observed outcomes.

## P03-015

Clicking button A (glyph g2) toggles its own value, leaving all other cells unchanged. Other cases are not specified. Counts: consistent 5, contradicted 1, unknown 3. Cross feedback: 1 counterexample (A=1 toggled to 0) and 5 uncertain cases (A=1 actions). Rule applies to all states, but behavior for A=1 remains untested.

## P03-016

Clicking button C when its value is 1 flips itself and the left neighbor B. The rule is supported by one positive example but contradicted by one case, with uncertain outcomes in other scenarios where the condition is unmet or untested.

## P03-017

When the action is clicking button B (glyph 'g1'), the next state is the current state with the value at position B (index 1) flipped (0 becomes 1, 1 becomes 0). This rule applies when the clicked cell is 'g1' and only affects the clicked cell itself, leaving all other cells unchanged.

## P03-018

Clicking button F (glyph g2) when its value is 1 flips itself, the left neighbor (E), and the cell above (C). The rule applies only when the clicked cell is 1, and other cases are left open.

## P03-019

Clicking a g2 cell that is 1 flips it to 0 and toggles its up and left neighbors regardless of their state. Counts: consistent 1, contradicted 4, unknown 5. In-bucket example: before 110001001, action F (g2=1) produces 111010001. Cross-feedback shows 4 counterexamples where neighbors flipped from 1→0 or 0→1, contradicting original 'from 0→1' claim. Revised rule matches all observed changes by allowing toggling (0↔1) for neighbors. Uncertain cases occur when g2 cell is 0 (no rule applies). The condition separates valid cases (g2=1) from others, with full update preserving unaffected cells. The rule remains consistent with the single positive example and all observed changes, though untested scenarios remain open.

## P03-020

When the action is C (button C) and the clicked cell is 0, it flips to 1; all other cells remain unchanged. This rule applies when the before state has the clicked cell as 0, as observed in all provided transitions where clicking C changed it from 0 to 1 without affecting other positions.

## P03-021

Clicking button D (glyph g3) toggles its own value. The rule applies when the action is D, and the next state is the same as before except the value at position D (index 3) is flipped.

## P03-022

When the action is E, flip E. Other cases are left open.\n\nCounts: consistent=4, contradicted=1, unknown=0\n\nIn_bucket: 4 examples where E=0 flipped to 1.\n\nCross_feedback: 1 counterexample where E=1 flipped to 0, violating the original rule's scope.\n\nRevised rule: Clicking E always flips its value regardless of prior state.\n\nUncertain: No other cases observed.\n\nConclusion: The update is to flip E when clicked, without condition on its prior value.

## P03-023

When the action is F (button F with glyph g2), the next state is determined by flipping the value of F. If F was 0, it becomes 1; if it was 1, it becomes 0. No other cells are affected, and the rule applies unconditionally for this action.

## P03-024

Clicking button G (glyph g3) flips its value, leaving all other cells unchanged regardless of their state. The rule applies to both 0 and 1 values of G, with no exceptions or additional conditions.

## P03-025

When the action is H, flip the cell's value regardless of its current state. This rule applies specifically to the 'g1' glyph and ensures the clicked cell changes state with each click, irrespective of its prior value.

## P03-026

When the action is 'I', flip the clicked cell. All other cells remain unchanged.
