# L1 Skill Library

## P02-001

When a button with glyph 'g1' is clicked and its value is 1, flip the clicked cell and the cell directly below it.

## P02-002

When the action is on a cell with glyph 'g1' and its value is 1 before the click, toggle the cell and the cell directly below it.

## P02-003

When clicking button B (glyph g3) and the cell is 1, it flips to 0, and the right neighbor (C) flips to 0 if it was 1. This rule applies based on the clicked cell's value and its right neighbor's original state.

## P02-004

When clicking a button with glyph g3, flip the clicked cell and update the right neighbor based on the original clicked and neighbor values: if (clicked, neighbor) = (0,0) → 0, (0,1) → 1, (1,0) → 1, (1,1) → 0. The clicked cell always flips, while the right cell depends on the original state. This rule explains all consistent and counterexample cases, including scenarios where the right cell remains unchanged. The condition is that the glyph is g3, and the update applies only to the clicked cell and its right neighbor, with no chained effects.

## P02-005

Clicking a cell with glyph g2 toggles its value (0 becomes 1, 1 becomes 0) regardless of its original state. The stencil is 'self', affecting only the clicked cell. This rule applies universally to all transitions involving glyph g2, as evidenced by both consistent cases and the counterexample where the cell was 0 before the click and flipped to 1.

## P02-006

When the action is on a cell with glyph g2 and the cell's value is 1 before the click, the cell is flipped to 0, and no neighbors are affected. This is determined by the original state of the clicked cell (1) and the absence of neighbor changes in all observed transitions.

## P02-007

Clicking button E (glyph g2) toggles its value (0→1 or 1→0) regardless of its current state, with no changes to neighbors. This rule reconciles in_bucket examples (where E=1→0) and cross_feedback counterexamples (where E=0→1), as the original claim was incomplete. The condition is that E's state is flipped irrespective of its pre-action value, aligning with all observed transitions. The update applies independently of other cells' states, as per the task guide.

## P02-008

When the action 'F' is taken and the original value of F is 1, F is set to 0, but I is only set to 0 if I was originally 1. This rule is supported by 4 consistent examples but contradicted by 2 counterexamples where I remains 1 despite F being 1. The condition hinges on F's original value and I's original value: if F=1 and I=1, both become 0; if F=1 and I=0, only F becomes 0. The rule is incomplete as counterexamples show I's state depends on additional factors not specified in the evidence.

## P02-009

Clicking a g1 glyph cell with value 1 flips it to 0 and sets its down-right neighbor to 1.

## P02-010

When the action is on button G (glyph 'g3') and its value before the click is 1, the clicked cell (G) and its right neighbor (H) both flip (0→1 or 1→0). This rule applies only when the clicked cell's pre-click value is 1, independent of other cells or their states.

## P02-011

Clicking button G (glyph g3) with a state of 1 flips its right neighbor (H) if it is 0, and flips its left neighbor (F) if it is 1. This is determined by the glyph's rule table, where (clicked=1, neighbor=0) → 1 and (clicked=1, neighbor=1) → 0, affecting neighbors F and H based on their original values.

## P02-012

Clicking a button with glyph 'g1' that is 1 before the action flips it to 0, with no changes to other cells.

## P02-013

When the action is on a cell with glyph 'g3' and the clicked cell's value is 1, it flips to 0. Neighbors are unchanged, and the rule applies only when the clicked cell is 1.

## P02-014

Clicking a cell with glyph 'g1' and value 0 flips it to 1, with no neighbor changes. The rule applies only when the clicked cell is 'g1' and its value is 0, resulting in a single flip without affecting adjacent cells.

## P02-015

Clicking button B (glyph g3) flips its value regardless of its current state. The rule applies only to glyph g3, flipping its value from 0 to 1 or 1 to 0, with no exceptions based on initial value. Other cells remain unchanged.

## P02-016

Clicking a cell with glyph g2 flips its value. When the action is 'C' (glyph g2), the clicked cell's value is toggled (0→1 or 1→0) independently of neighbors, as transitions show consistent flips at position 2 (C) across all before states.

## P02-017

When the action is D (glyph g2) and the cell is 0, it flips to 1. This rule applies to glyph g2 cells, where clicking a 0 cell changes it to 1, as observed in all transitions where the before state has D as 0 and the next state has D as 1.

## P02-018

Clicking 'E' (glyph 'g2') toggles its state (0↔1) and affects no neighbors. This is confirmed by all examples, including the counterexample where 'E' changes from 1 to 0, which aligns with the flip rule. The initial claim was incomplete, as it only described the 0→1 case, but the flip rule applies universally. The counterexample is consistent with the rule, as 'E' was 1 before and 0 after, demonstrating the toggle behavior. No exceptions or hidden causes exist; the rule holds for all cases.

## P02-019

Clicking button F (glyph g1) flips its value. If the clicked cell is 0, it becomes 1 and no neighbors are modified. If the clicked cell is 1, it becomes 0 and all neighbors are flipped (1→0, 0→1). This rule reconciles in_bucket examples (consistent flips for 0→1) and cross_feedback counterexamples (flips for 1→0 with neighbor changes). The rule depends on the clicked cell's value, not its glyph, and applies independently of the goal or remaining clicks.

## P02-020

When clicking a cell with glyph g3 and it is 0, flip it to 1. No neighbors are affected, as the transition rule for g3 specifies a self-stencil with no neighbor updates.

## P02-021

Clicking button H (glyph g1) when it is 0 flips it to 1, and neighbor I becomes 1 if it was 0. This is determined by the transitions where H=0 and I=0 → H=1, I=1; H=0 and I=1 → H=1, I=1; and H=0 and I=0 → H=1, I=1, consistent with the rule. The fourth transition may be an exception or error, but the primary rule applies to the majority of cases.

## P02-022

Clicking a button with glyph 'g3' flips its value regardless of original state. This rule applies when the action is on a 'g3' glyph, as evidenced by the consistent state change in the 8th position (button 'I') across all transitions, including cases where the original value was 1 (e.g., '010000101' → '010000100'). The cross-feedback counterexample (original '1' → '0') confirms the flip behavior, aligning with the observed pattern of toggling between 0 and 1. The rule is validated by both positive examples (0→1) and the counterexample (1→0), demonstrating that the action consistently inverts the clicked cell's value.
