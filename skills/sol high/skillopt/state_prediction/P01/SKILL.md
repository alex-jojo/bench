

### Infer transitions from full-board observations
Pool compatible before-and-after boards from the same ruleset, including failed attempts. Use the stated cell order and group observations by glyph and the clicked cell’s pre-click bit. Describe effects as offsets from the clicked cell and test each candidate rule against the entire observed successor, including unchanged cells. Off-board offsets and unobserved branches provide no evidence; an unchanged cell may reflect no effect, a condition that did not fire, or an assignment to its existing value. Simulate every effect from the original board, apply changes simultaneously, clip at the boundaries, and do not chain effects.

### Search for an exact finish within the remaining clicks
Use bounded breadth-first search over full board states instead of choosing clicks by immediate mismatch count. Under a known rule, if the budget is a maximum, keep the earliest visit to each board and stop once the goal is reached; if the goal is checked at a fixed depth, key visits by both board and remaining clicks. Reconstruct a valid path and do not spend extra clicks merely to exhaust a maximum. With one click left, compare every candidate’s full predicted successor with the exact goal under the applicable rules before choosing.

### Probe only uncertainty that affects the plan
Prefer a route that reaches the goal under every still-plausible rule. If none is available, favor a click that distinguishes rules affecting the finish and preserves a goal-reaching continuation within the reduced budget in as many observable outcome branches as possible. Prefer probes that put disputed offsets in bounds. Revisit or reverse a move only if it helps a feasible route or provides information worth the click cost. After each click, compare the full observed successor with the predictions, update the rule candidates, and replan from the actual board and remaining clicks.

For the same glyph, pre-click branch, and in-bounds offset, compare observations where the affected cell starts at 0 and at 1. This helps distinguish a toggle, a fixed assignment, and no effect.
