```markdown
---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Logic
1. For each button press:
   a. Evaluate the current connectivity classification (direct/indirect/disconnected) of the inspection pair **before** the press.
   b. If the pair is **direct** (track exists), **remove** the track.
   c. If the pair is **indirect** or **disconnected** (no track), **add** the track.
2. **Only modify the track between the inspection pair's stations**; do not affect unrelated tracks.
3. **Classification is based solely on the presence of the direct track**, not indirect connections.
```