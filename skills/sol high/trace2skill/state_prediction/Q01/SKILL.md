---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

- Before every recorded or requested press, use `inspection_colors` to locate both inspected cards in that press's pre-action queue. Classify it as `BOTH_LEFT` (both in positions 1–3), `BOTH_RIGHT` (both in positions 4–6), or `SPLIT` (one in each half). Recompute the case even when the key repeats. The inspected color selects the case, not necessarily the cards that move.
- Compare only transitions for the same `(key, case)`, including valid transitions from failed attempts. Cite the supporting step numbers, both inspected cards' starting positions, and the output order as a sequence of 1-based input positions. Match all six exact IDs, including fixed slots, and check whether the other cards retain their relative order. A same-color swap changes the queue even if the color pattern stays the same; a press is a no-op only if all six IDs stay in place. If a rule swaps a pair, it swaps their current order and can undo an earlier swap.
- Replay fixed-slot and inspected-card-relative candidates against every matching observation. Look for a same-case layout where their predictions differ. Repeats at the same inspected positions, even with the inspected IDs reversed, can confirm the observed move without distinguishing the rules. If the fitting candidates agree on the requested queue, report all six IDs front to back, exactly once each, and note any unresolved rule. If they disagree, give the conditional full queues and identify the disputed slots or effects. Leave unobserved pairs unknown; do not borrow another pair's rule or assume a no-op.
- When verifying a multi-press attempt, check that each after-queue exactly matches the next before-queue. Count every press against the budget, including no-ops, and stop at the first exact target match by full card-ID order, even if budget remains. A verified route supplies evidence only for the key–case pairs it uses; do not infer a rule from the move needed to reach the target.
