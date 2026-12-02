name: r03-next-state
description: Predict the complete state after one action.

## Transition rules

1. **Track Toggle Rule**: Pressing a button toggles the presence of the track specified in its inspection_pair (e.g., K1 toggles AB). Verify the pre-press presence/absence of this track before applying the change.
2. **Connection Classification**: For a pair, check if the direct track exists (direct). If absent, evaluate indirect connections via other tracks. If no path exists, classify as disconnected.
3. **Isolation Guardrail**: Only the track in the inspection_pair for the pressed button may be modified. All other tracks remain unchanged.
4. **Cascading Effects**: Changes to one track may affect indirect connections, so re-evaluate all pairs after applying the toggle.

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.