```markdown
---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules
If the assigned pair is classified as 'disconnected', add the track between the stations. If directly connected, remove the track. If indirectly connected, no change. Button presses strictly toggle the track in the inspection_pairs, overriding any ambiguous or conflicting intermediate effects.

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.
```