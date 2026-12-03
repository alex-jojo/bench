---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Before each recorded or proposed press, locate both cards of the chosen key’s inspection color in the current queue (K1 red, K2 blue, K3 green). Classify the pre-press case as BOTH_LEFT (both in positions 1–3), BOTH_RIGHT (both in positions 4–6), or SPLIT (one in each half).

Pool observations from all attempts in the same instance, including failed attempts, by key and case. Compare the exact before-and-after card IDs to determine which cards moved or swapped and which kept their relative order. Cite the trace and step, the inspected cards’ starting positions, and the relevant movements or preserved order. Use different starting layouts for the same key and case to distinguish fixed-position moves from moves that follow the inspected cards. Discard any rule contradicted by a pooled observation; keep competing explanations only while all the evidence fits them. Mark a key/case pair untested only if no attempt in the instance records it.

Apply the surviving rules for the requested key and current case. If they agree, give the complete resulting queue in order even if the underlying rule is not uniquely determined. If they disagree or the case is untested, state what remains unresolved rather than guessing.

## Route check

If planning presses to reach a target, simulate them from the current queue before committing to the route. Reclassify the case before each simulated press and apply each candidate rule consistently. Check that the route reaches the exact target card order within the remaining budget, counting no-op presses and stopping at the first target hit. If the route depends on an untested case or surviving rules predict different queues along it, label the route provisional.