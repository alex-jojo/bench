# L1 Skill Library

## P11-001

When the action is clicking a button with glyph 'g3', the next state is computed by flipping the clicked cell and its right neighbor. This rule applies if the clicked cell's glyph is 'g3', ensuring the clicked cell and its right neighbor are toggled regardless of other cells' states.

## P11-002

When the action is on a 'g3' glyph and the clicked cell's value is 1, flip the clicked cell to 0; all other cells remain unchanged.

## P11-003

When the action is clicking a cell with glyph 'g1' and its value is 1, the next state toggles the clicked cell and the cell directly below it. Otherwise, the rule does not apply.

## P11-004

Clicking button B (glyph g1) flips its value from 1 to 0 if it was 1 before the click. Other cells remain unchanged. This rule applies when the clicked cell is 1; if it is 0, no change occurs.

## P11-005

When the action is 'C' and the value of C is 1, flip C to 0 and leave all other cells unchanged.

## P11-006

Clicking button D (glyph g2) flips its value regardless of its previous state, leaving all other cells unchanged. This rule applies when the clicked cell is D, as observed in all transitions where D changes value without affecting neighbors.

## P11-007

Clicking a cell with glyph 'g2' flips its value regardless of its current state. When the clicked cell is 'E' (glyph 'g2'), the next state is computed by flipping 'E's value, leaving all other cells unchanged. This rule applies to all 'g2' cells, irrespective of their pre-click value, as evidenced by both consistent and contradictory cases. The initial condition restricting flips to '1' values was unsupported by cross-feedback examples where '0' values were flipped to '1'. The rule remains valid for all 'g2' cells, with no exceptions observed in the provided data.

## P11-008

When the action is clicking button F (glyph g1), flip the clicked cell (F) and the cell directly below it (I). Otherwise, leave the state unchanged. This rule applies regardless of the clicked cell's initial value, ensuring consistent behavior for all states. The counterexamples in cross_feedback were invalid because they incorrectly assumed the rule depends on the clicked cell's value, which it does not. The revised rule aligns with all observed outcomes, including cases where F=0, as it mandates flipping both F and I unconditionally. This eliminates contradictions and ensures the update is deterministic and fully specified by the action and glyph, not the cell's prior state.

## P11-009

When the action is F (glyph 'g1') and the cell F is 1, the cell F becomes 0. Other cases are left open.

## P11-010

Clicking button G (glyph g1) flips its state regardless of its previous value, with no conditions on the pre-action state. The rule applies universally to G, flipping its value from 0 to 1 or 1 to 0, while leaving all other cells unchanged. The original skill's condition restricting this to G=1 was incorrect, as counterexamples show G=0 also triggers a flip to 1. The update is deterministic for G alone, with no neighbor interactions or dependencies on other cells' states. The rule separates cases where G is clicked from those where it is not, with no exceptions or hidden causes. Uncertainty remains about other glyphs' behavior, but G's rule is fully defined by this action-only flip mechanism.

## P11-011

When the action is H (glyph g3) and the clicked cell is 1 and the cell to the right (I) is 0, the next state toggles the clicked cell and the cell to the right. Other cases are left open.

## P11-012

When the action is H and the current value of H is 1, the next state of H becomes 0 and the right neighbor (I) becomes 1, while all other cells remain unchanged. This rule applies specifically to the clicked cell H when it is in state 1, toggling it to 0 and setting its right neighbor to 1 without affecting other positions or neighboring cells beyond I. The update is deterministic based on the clicked cell's state and its immediate right neighbor's original value, ensuring no chained effects or boundary violations.

## P11-013

Clicking button I (glyph g3) toggles its state regardless of its previous value. All other cells remain unchanged.

## P11-014

When the action is clicking button A, flip A and B if B was 1; otherwise, flip A only.

## P11-015

Clicking a cell with glyph g3 toggles its own state. If the clicked cell is 0, it becomes 1; if it is 1, it becomes 0. All other cells remain unchanged.

## P11-016

Clicking button B (glyph g1) flips its value regardless of its original state. The rule applies universally to all instances of g1, as evidenced by both consistent transitions where B changes from 0→1 and counterexamples where B changes from 1→0. This behavior aligns with the observed pattern that clicking g1 always inverts its value, irrespective of prior state, and is independent of neighboring cells or other glyphs. The initial hypothesis restricting flips to 0→1 was incomplete, as counterexamples demonstrate that 1→0 flips also occur when B is clicked. The rule remains deterministic and unambiguous, with no exceptions observed in the provided data.

## P11-017

Clicking button C (glyph g2) toggles its value regardless of its prior state. Only the clicked cell updates; neighbors remain unchanged. This rule applies exclusively when the clicked cell has glyph g2 and is targeted by the action, with no dependency on its current value of 0 or 1. All other cells remain unaffected by the click. The update is deterministic and applies uniformly to all instances of glyph g2 when clicked, irrespective of their initial state. The rule does not extend to other glyphs or cells outside the clicked target. The observed counterexamples demonstrate that the prior claim of conditional behavior (based on 0/1 state) was incorrect, and the correct behavior is universal toggling for glyph g2 clicks. The skill's original restriction to 0-only behavior was unsupported by the evidence and contradicted by the cross-feedback examples, which showed toggling from 1 to 0 as well as 0 to 1. The revised rule accounts for all observed cases without exceptions or hidden conditions.

## P11-018

When the action is clicking button D (glyph g2), flip its value regardless of current state. All other cells remain unchanged.

## P11-019

Clicking a cell with glyph 'g2' toggles its own value, unaffected by neighboring cells. This rule applies exclusively to 'g2' glyphs, ensuring the clicked cell flips between 0 and 1 while preserving all other cells' states.

## P11-020

When the action is F and the clicked cell (F) is 0, toggling F and I occurs. This rule applies when the clicked cell's value is 0 and the neighbor I is 0, leading to both F and I changing to 1. Other conditions or variations are left open, as the observed effect depends on specific before states not fully generalized here.

## P11-021

When the action is F and the cell F is 0, it becomes 1; other cells remain unchanged. This rule applies when the clicked cell (F) is 0, ensuring it flips to 1 while preserving all other values.

## P11-022

When the action is G and the clicked cell (position 7) is 0, flipping it to 1 and leaving other cells unchanged. If the clicked cell is 1, the rule is not specified here.

## P11-023

When the action is H and the clicked cell (H) is 0 and its right neighbor (I) is 1, the next state flips H to 1 and I to 0, leaving other cells unchanged. Otherwise, the effect is undefined.

## P11-024

Clicking H (glyph g3) when its value is 0 flips it to 1, and all other cells remain unchanged. This applies when the before state of H is 0.

## P11-025

When the action is 'I', the next state of the 9th position (button I) is 1 - its current value. All other cells remain unchanged.,
