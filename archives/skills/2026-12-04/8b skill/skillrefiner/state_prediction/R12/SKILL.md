name: r12-next-state
description: Predict the complete state after one action.

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Rules:
1. Pressing a button toggles the track between its assigned stations (add if absent, remove if present) - this action may create or break indirect connections through existing tracks.
2. Button actions may add/remove tracks outside the inspection pair; classification must consider all routes (direct/indirect/disconnected) between stations.
3. The same button and relationship do not guarantee the same edit - actual state changes depend on current track states and connectivity.

### Classification Guidelines:
- Direct: A track exists between stations, even if other routes also exist.
- Indirect: No direct track exists, but stations are connected through other stations.
- Disconnected: No route connects the stations.

### Guardrails:
- Assume buttons may affect tracks beyond their inspection pair, creating indirect effects.
- Always verify connectivity states by checking all possible routes, not just direct tracks.
- Track states are context-dependent and may change based on existing network configurations.