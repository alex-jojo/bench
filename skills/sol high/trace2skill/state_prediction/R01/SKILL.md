---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

1. Use `inspection_pairs` to find the assigned pair. Classify it on the `before` map of each recorded and requested press, even when the same button is pressed consecutively: **direct** if the pair's track exists, even with an alternate route; **indirect** if no direct track exists but a route connects the pair; **disconnected** if no route exists.
2. Normalize undirected tracks (`BA` and `AB` are the same) and compare the complete recorded maps. A track only in `after` was added; a track only in `before` was removed. Record the exact edit by `(button, pre-press relationship)` within the instance. The edited track can be anywhere on the map, and failed attempts can still provide valid transitions.
3. State the requested pair's relationship and name a connecting route if it is indirect. Cite a recorded press with the exact matching key, explaining what establishes its relationship and which track changed. Apply the supported edit once and return the complete track set with every other track unchanged. If the key is unobserved, report the effect as unresolved. Do not borrow another case's edit, infer one from the goal or score, or assume no change or reversal on a repeated press.
