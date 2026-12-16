# L1 Skill Library

## P10-001

When the clicked cell's glyph is g3 and its value is 1, flip its value to 0.

## P10-002

When the action is C and the clicked cell is 1, toggle the clicked cell and its left neighbor.

## P10-003

When the action is 'B', toggle the clicked cell's value regardless of its initial state. This rule applies because all observed transitions show B changing from 0 to 1 or 1 to 0, indicating a direct toggle of the clicked cell's value irrespective of its prior value. The initial hypothesis that only 1s would toggle was incorrect, as counterexamples demonstrate that 0s also toggle. The rule remains consistent across all examples, with no exceptions observed. The unaffected cells are preserved as per the task guidelines.

## P10-004

When the action is 'C' and the cell 'C' is 1 before the action, the cell 'C' becomes 0, and its left (B) neighbor becomes 0. All other cells remain unchanged.

## P10-005

Clicking button D toggles its value regardless of its initial state. The update is a direct flip of D's value, unaffected by neighboring cells or other factors. This rule applies uniformly across all observed cases, including both positive examples and counterexamples, with no contradictions remaining. The exact update for D is to invert its value, with no exceptions or additional conditions. The skill is validated by the complete alignment of predicted and actual outcomes across all examples, including previously considered counterexamples. Unobserved cases are left open as the rule applies deterministically to all states of D.

## P10-006

When the clicked cell has glyph 'g2', flip the clicked cell. If the clicked cell was 1, flip its right neighbor.

## P10-007

When the action is clicking button E (glyph g2) and the value of E is 1, the next state sets E to 0 and leaves all other cells unchanged. This rule applies when the clicked cell is 1, toggling it to 0 without affecting neighbors.

## P10-008

Clicking button F toggles its value regardless of its previous state. All other cells remain unaffected. This applies when the clicked cell (F) is toggled, with no dependency on neighboring cells or other conditions.

## P10-009

Clicking button G (glyph g2) flips itself and its right neighbor H if the value of G was 1 before the click.

## P10-010

Clicking button G (glyph g2) when its value is 1 flips it to 0, leaving all other cells unchanged. This rule applies specifically to the before state where G is 1, as demonstrated by the transitions showing G changing from 1 to 0 while other cells remain unaffected.

## P10-011

Clicking a cell with glyph g3 and value 1 flips the clicked cell and its left neighbor to 0. The rule applies when the clicked cell is 1 and has glyph g3, affecting the clicked cell and its left neighbor by setting them to 0 regardless of their original values.

## P10-012

When the action is H (glyph g1), the clicked cell's value is flipped.

## P10-013

When the action is 'I', the value of the clicked cell (I) is toggled from 1 to 0 if it was 1, and remains unchanged otherwise. All other cells stay the same. This rule applies only when the clicked cell's original value is 1, as observed in the transitions where I was 1 before the action.

## P10-014

When the action is A and the clicked cell (A) is 0, the next state of A is 1. Other cases are left open.

## P10-015

When the action is clicking a cell with glyph 'g3', the next state flips the clicked cell and its left neighbor if the clicked cell was 0 and the left neighbor was 0; otherwise, only the clicked cell is flipped. Otherwise, the state remains unchanged.

## P10-016

When the action is B and the cell B is 0, flipping it to 1 changes only B, leaving other cells unchanged. This rule applies when the clicked cell (B) is 0, as observed in transitions where B transitions from 0 to 1 while other cells remain unchanged.

## P10-017

When the action is C (glyph g3) and the clicked cell is 0, the clicked cell flips to 1, and the left and right neighbors (B and D) flip if they are 0. This rule applies only when the clicked cell's value is 0, as demonstrated by the transitions where C changed from 0 to 1 and neighbors toggled based on their original values. Other cases are left open.

## P10-018

When the action is clicking D (glyph g1) and the cell D is 0, flip it to 1; otherwise, no change.

## P10-019

Clicking button E (glyph g2) when its value is 0 flips it to 1, leaving all other cells unchanged. This rule applies only when the clicked cell is E and its value is 0, with no other conditions affecting the outcome.

## P10-020

When the action is 'F' and the value of cell F is 0, the next state is the same as the before state except cell F is flipped to 1. All other cells remain unchanged.

## P10-021

Clicking G (g2) when it's 0 flips G to 1 and flips H (from 1 to 0) if H is 1. Applies only when G=0 and H=1, leaving other neighbors open. Counts: 3 consistent, 0 contradicted, 0 unknown. In-bucket examples show G=0 triggering G→1 and H→0. Cross-feedback shows uncertainty when G=1, as rule scope not met.

## P10-022

When the action is G (glyph g2) and the clicked cell is 0, the next state flips the clicked cell to 1 while setting the right neighbor H to 0 if it was 1. This rule applies exclusively to G's state and its right neighbor H when the glyph is g2 and the initial state of G is 0, as evidenced by consistent transitions in in_bucket examples. Counterexamples involving H changes or other glyphs fall outside this rule's scope, indicating unobserved interactions or alternative rules for other glyphs or states.

## P10-023

When the action is clicking button I (glyph g3) and its value is 0, toggle itself and the left neighbor H to 1. This rule applies when the clicked cell is 0, ensuring the specific state changes observed in the transitions.

## P10-024

Clicking button H (glyph g1) when its value is 0 flips it to 1, leaving all other cells unchanged. The rule applies only when the clicked cell (H) is 0; other cases are left open.

## P10-025

When the action is on button 'I' with glyph 'g3' and its before state is 0, the next state of 'I' is 1. All other cells remain unchanged.
