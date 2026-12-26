---
name: tk01-next-state
description: Predict the complete four-tank state after one specified valve opening.
---

## Predict the next state

1. Classify the specified valve using its assigned pair before the opening: V1 compares A with B, V2 compares B with C, and V3 compares C with D. The case is HIGH if the left level is greater, EQUAL if the levels match, and LOW if the left level is smaller.
2. Pool all recorded transitions from the same instance that match the valve and case, including transitions from attempts that exhausted their budget. Reward indicates goal attainment, not whether a transition is valid evidence. For each tank in [A, B, C, D] order, including tanks outside the valve's pair, keep only changes `d` in `{-1, 0, +1}` for which `after = max(0, before + d)` holds across all matching observations. A 0-to-0 observation permits both -1 and 0; a matching observation that starts above zero can distinguish them. If the case was never observed, retain all three candidates for each tank.
3. Apply the matching changes simultaneously to the requested before-state and floor each result at zero. Give the complete [A, B, C, D] result and briefly cite the recorded steps that support it. Report uncertainty only for tanks whose remaining candidates produce different resulting levels. Do not recap unrelated cases or list unknowns that cannot affect the prediction.

## When choosing openings to reach a goal

Before spending an opening, search for a sequence of predictable transitions that reaches the exact four-tank goal within the remaining budget. Recompute the comparison from each simulated pre-opening state and apply the zero floor at every step. Reject a simulated state if any tank is farther from its target than the number of openings left; no tank can change by more than one per opening.

If a known sequence reaches the goal, take its first action instead of spending openings cataloging or reconfirming effects. If no known sequence reaches the goal, an unresolved case is still an option: favor reaching or testing one whose possible effects could help close the remaining gaps without violating the per-tank budget bound, rather than repeating a known dead end.