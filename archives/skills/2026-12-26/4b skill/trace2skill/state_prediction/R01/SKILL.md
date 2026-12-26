---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair to Track Mapping
When pressing a button, the inspection pair defines the exact track to modify. For example:
- K1 (AB) → track AB
- K2 (CD) → track CD
- K3 (BE) → track BE

### Pre-Press State Check
Before applying an action, verify if the inspection pair's track exists in the current state. If it does, modify it; if not, do not assume it exists.

### Relationship Determination
Assess the pre-press state of the inspection pair:
- **Direct**: Track exists between the stations.
- **Indirect**: Track doesn't exist but stations are connected via other tracks.
- **Disconnected**: No route connects the stations.

### Action Rules
1. **Direct**: Add/remove the direct track between stations based on goal-state requirements.
2. **Indirect**: Add the direct track to establish connectivity if it bridges disconnected components.
3. **Disconnected**: Add the direct track to create necessary connections.

### Constraints
- Always edit only the track specified by the inspection pair.
- Preserve tracks in the goal state unless explicitly required by the action's rules.
- Remove non-goal tracks not part of the final configuration.
- Verify edits against the goal's required connectivity patterns.

### Steps:
1. Identify the exact track via inspection pairs.
2. Verify existence in current state.
3. Compare with goal state to determine add/remove.
4. Remove all non-goal tracks.
5. Add missing tracks even if not directly related.

### Success Patterns:
- Use temporary indirect tracks (e.g., BE) as bridges.
- Prioritize inspection pairs when aligning with goal.
- Verify post-edit connectivity for inspection pairs.
