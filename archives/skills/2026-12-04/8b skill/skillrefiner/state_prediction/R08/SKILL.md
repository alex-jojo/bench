name: r08-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rules
1. When button KX is pressed, toggle the track between its inspection_pair stations (add if absent, remove if present) and leave all other tracks unchanged.
2. After applying the toggle, classify the inspection_pair as:
   - **direct**: A direct track exists between them (regardless of other paths)
   - **indirect**: No direct track exists but stations are connected via other tracks
   - **disconnected**: No path exists between stations
3. Always check for existing indirect paths before classification (even if direct track is absent)

### Guardrails
- Button presses only modify the track explicitly listed in inspection_pairs; other track changes are unintended
- Do not assume the same button always produces the same edit (toggle behavior may vary based on state)

### Classification Priority
Direct track presence > indirect connectivity > disconnected state