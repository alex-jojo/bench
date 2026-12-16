# L1 Skill Library

## P09-001

When the action is 'A' and the clicked cell (A) has glyph 'g2', flip its value. Other cells remain unchanged. This rule applies regardless of the clicked cell's initial state, ensuring the first color (A) toggles between 0 and 1 while preserving the rest of the board.

## P09-002

When action B is performed and the clicked cell (B) is 1, it flips to 0; all other cells remain unchanged.

## P09-003

Clicking a g1 cell that is 1 flips the clicked cell, its right neighbor, and its down neighbor.

## P09-004

When the action is D and the before state of D is 1, then set D and E to 0. All other cells remain unchanged.

## P09-005

When the action is D and the clicked cell is 1, the next state is obtained by flipping the clicked cell (D) and the cell two positions to the right (G). This rule applies when the clicked cell's value is 1, ensuring D and G flip while other cells remain unchanged.

## P09-006

Clicking a button with glyph 'g1' when its value is 1 flips it to 0. This rule applies when the clicked cell is 'g1' and its value is 1, changing it to 0 while leaving all other cells unchanged.

## P09-007

Clicking a cell with glyph 'g1' and value 1 flips the cell and toggles the right neighbor's value if the right neighbor is 1. This rule applies when the clicked cell's original value is 1 and its glyph is 'g1', ensuring the cell is flipped and the right neighbor is toggled only if it was 1 before the click. If the right neighbor is 0, it remains unchanged. The rule ensures the cell and its right neighbor are updated based on their original states, maintaining consistency with observed behavior in both positive examples and counterexamples. The condition on the right neighbor's value resolves discrepancies in previous rule applications, aligning with all provided evidence without contradiction.

## P09-008

When the action is E and the value of E is 1, the next state has E set to 0, and the right neighbor (F) is set to 0 regardless of its original value. Other cells remain unchanged. This rule applies specifically to the glyph g1, where clicking a 1 flips it to 0 and the right neighbor (F) to 0, while preserving other values.

## P09-009

When the action is to click a button with glyph 'g2', flip the clicked cell and flip all adjacent cells that were 0 to 1. This rule applies to all 'g2' buttons, regardless of their initial value, and affects only the clicked cell and its adjacent cells based on their pre-click state.

## P09-010

Clicking button G (glyph g3) flips its value regardless of its initial state. The rule applies universally to all values of the clicked cell, as evidenced by consistent flipping in both positive examples (1→0) and counterexamples (0→1). The initial claim restricting the rule to 1→0 was incorrect, as counterexamples demonstrate the flip occurs for 0→1 as well. The update is a direct flip of the clicked cell's value without conditions on its prior state, with no effect on other cells.

## P09-011

When the action is H, flipping its value (0 becomes 1, 1 becomes 0) produces the observed effect. No other cells are affected by this action. The rule applies regardless of H's prior state. The in_bucket examples show H=1 flipping to 0, while cross_feedback examples show H=0 flipping to 1, confirming the consistent toggle behavior. The original skill's 'no change' clause for H=0 is invalid as counterexamples demonstrate change occurs in all cases.

## P09-012

Clicking button I flips its value regardless of its state, leaving all other cells unchanged. The rule applies to button I irrespective of its prior value, and the effect is deterministic based on the original state before the click. Other scenarios remain unobserved and unspecified.

## P09-013

Clicking button A flips its value, leaving all other cells unchanged. This applies when the clicked cell is A regardless of its value. However, the rule's applicability is uncertain when the clicked cell's value is 1 due to conflicting evidence in cross_feedback. The exact update is to invert A's value, with no effect on other cells. The condition remains open for cases where A is 1, as the evidence neither confirms nor refutes the rule's extension to those scenarios.

## P09-014

When the clicked cell (C) is 1, flipping it and its left neighbor (B) changes their values. The rule applies if the clicked cell is 1, causing the clicked cell and its left neighbor to flip.

## P09-015

When clicking button C (glyph g2), flip the clicked cell (C) regardless of its state. Additionally, if the neighbor B was 0, flip B. This rule is validated by all observed transitions, with no contradictions in the data, leaving no unobserved cases.

## P09-016

When the action is B, it flips its value. All other cells remain unchanged.

## P09-017

When the action is clicking a g2 button that is 1, flip the clicked cell to 0, and set its up and left neighbors to 1 if they were 0. This rule applies specifically to the clicked cell's value and its adjacent neighbors, ensuring the next state reflects these changes while leaving other cells unchanged.

## P09-018

Clicking a cell with glyph g2 toggles itself, the cell to its left, and the cell above it, regardless of its value. The update applies to all three cells, flipping their states based on their original values and the clicked cell's original value. The rule is independent of the clicked cell's value and applies uniformly to all g2 cells.

## P09-019

When the action is clicking a button with glyph 'g2' and the clicked cell's value is 0, flip the clicked cell and the cell directly above it. This rule applies based on the observed effect where clicking F (a 'g2' cell with value 0) changes F and the cell above it (C) from 0 to 1, while other cells remain unchanged.

## P09-020

When the action is 'C' and the clicked cell (C) is 0, flip it to 1 and leave all other cells unchanged.

## P09-021

When the clicked cell (button D) has glyph g1 and its value is 0, the next state is computed by flipping the clicked cell, its right neighbor (E), and its down neighbor (G).

## P09-022

When the action is D and the clicked cell (D) is 0, flip the clicked cell and the cell to the right (E). Other cases are left open.

## P09-023

If the clicked cell is 0 and its glyph is g1, then flip the clicked cell and the cell directly below it.

## P09-024

Clicking button D toggles its value. Clicking a 0 toggles it to 1; clicking a 1 toggles it to 0. Clicking D also toggles its bottom neighbor (E) if it was 1. All other cells remain unchanged. The rule applies only to button D and its immediate neighbor E, and depends on their original states. Other buttons follow their own glyph-specific rules. The effect is deterministic and does not involve chaining or delayed changes. The skill is fully consistent with the in_bucket examples where E was toggled when it was 1, and partially contradicted by cross_feedback examples where F was not toggled as expected, but these cases may involve other glyph-specific rules or boundary conditions not observed in the in_bucket data.

## P09-025

When button E is 0, clicking it sets E to 1, sets F to 0, and sets H to 0, leaving all other cells unchanged.

## P09-026

When the action is to click cell E and the cell E is 0 and its right neighbor F is 1, toggle both cells E and F. Otherwise, leave all cells unchanged.

## P09-027

Clicking button F (glyph g2) when its value is 1 flips itself and its left neighbor E, while leaving all other cells unchanged.

## P09-028

When the action is clicking button E and the value of E is 0, the next state is obtained by toggling E and its down neighbor H. This rule applies when the clicked cell (E) is 0, ensuring the specific changes to E and H as observed in the transitions.

## P09-029

When the action is 'F' and the glyph is 'g2', flip the clicked cell and its left neighbor regardless of the cell's value. This rule applies to 'g2' glyphs and affects the clicked cell and its left neighbor by toggling their states from 0 to 1 or 1 to 0.

## P09-030

Clicking button E (glyph g1) flips its value regardless of its previous state. Other cells remain unchanged. If the clicked cell was 0, it becomes 1; if it was 1, it becomes 0. No other cells are affected by the click. The rule applies universally to E's state, not conditionally on its prior value. All changes occur simultaneously using the original board state. No chained effects or boundary interactions alter this behavior. The update is deterministic and isolated to the clicked cell's value inversion.

## P09-031

Clicking a 'g2' button with value 0 flips it to 1, leaving all other cells unchanged. This rule applies specifically when the clicked cell's original value is 0 and its glyph is 'g2', ensuring only the clicked cell changes state while others remain unaffected.

## P09-032

Clicking a 'g3' button flips the clicked cell. When the action is 'G', the clicked cell (position 7) is flipped regardless of its prior state. All other cells remain unchanged.

## P09-033

When the action is H and the clicked cell (H) is 0, flip it to 1 and leave all other cells unchanged. This rule applies only when the clicked cell's value is 0, as clicking a 1 would trigger different behavior not observed in the transitions.

## P09-034

Clicking button I (g1) toggles its state regardless of its initial value, leaving other cells unchanged. The rule applies when the clicked cell is I, and the next state is determined by flipping its value.
