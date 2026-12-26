---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Treat tracks as undirected. Before each recorded or requested press, classify the button’s assigned pair on the pre-press map: **direct** if its track exists, even if an alternate route also exists; **indirect** if there is no direct track but a route through other stations exists; **disconnected** if no route exists.

Compare each recorded press’s before and after maps to identify the exact track added or removed. The edited track may differ from the assigned pair. Within the same instance, record the edit under `(button, pre-press relationship)` and cite the step that establishes it. An unchanged map does not by itself establish which edit was selected. Use recorded map changes as evidence for edits, including in failed attempts. Use reward only to determine whether the attempt reached its goal within the action budget.

For the requested press, apply only the edit established for the matching button and relationship in this instance. An addition makes the track present; a removal makes it absent. If the track is already in the specified state, the map stays unchanged. Preserve all other tracks and report the complete resulting map. If no matching observation establishes the edit, mark the effect as unresolved rather than assuming no change.
