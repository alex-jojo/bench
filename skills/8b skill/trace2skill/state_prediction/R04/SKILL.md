---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Verification & Enforcement
1. **Button-Track Mapping**: Confirm the button's inspection pair (e.g., K3 → BE) before edits. Only modify the track explicitly defined by the pair; do not alter unrelated tracks (e.g., DE).
2. **Pre-edit Validation**: Verify the inspection pair's track exists or is absent in the pre-state. Preserve all initial state tracks unless explicitly removed by the action.
3. **State Retention**: After edits, validate all goal tracks (e.g., CE) are present. Avoid phantom removals by never deleting non-existent tracks (e.g., CD when not present).
4. **Track Presence Tracking**: Explicitly track the presence/absence of the inspection pair's track before and after edits. Introduce unintended tracks (e.g., AC) violates this rule and creates cascading errors.
5. **Edit Enforcement**: Add the track if absent; remove it if present. Never modify tracks outside the inspection pair's target.

### Inspection Pair Enforcement
1. **Verify the inspection pair**: Confirm the button's inspection pair (e.g., K1 → AB) and ensure edits target only this track. Buttons strictly modify their designated track: K1 → AB, K2 → CD, K3 → BE. Never alter unrelated tracks.
2. **Toggling rule**: Actions add/remove the inspection pair's track *only* if it does not already exist/exists. No other tracks may change.

### Key Strategies
- **Direct Connection Toggling**: Use inspection pairs (e.g., K1=AB) to add/remove direct tracks between stations. Verify connectivity via BFS/DFS post-edit.
- **Button-Specific Toggles**: Leverage buttons to manage critical tracks (e.g., K2=CD). Check if the track exists before modifying; remove if it interferes with the goal.
- **Inspection Pair Targeting**: Always align edits with the inspection pair's assigned stations (e.g., K3=BE). Apply changes directly to the track specified by the pair.

### Best Practices
1. **Use inspection pairs** to identify direct track edits (e.g., K1 toggles AB). Always check if the pair's track exists before pressing.
2. **Remove redundant tracks** (e.g., BE) first to simplify the map before adding required connections.
3. **Maintain button consistency**—apply the same edit for a button regardless of state (e.g., K3 always toggles BE). This ensures predictable transitions even with intermediate errors.

### Connection Type Rules
- **Indirectly connected**: Remove a non-inspection track that disrupts unnecessary paths (e.g., removing BD when AB is the inspection pair)
- **Disconnected**: Add the direct track between inspection pair stations (e.g., adding CD when CD is the inspection pair)
- **Directly connected**: Add new tracks without removing existing direct paths (e.g., adding CE while preserving AB)

### Goal-Aligned Track Prioritization
- Add tracks explicitly in the goal state first
- Remove tracks not required by the goal state last

### Inspection Pair Handling
1. **Check relationship**: Determine if the inspection pair is *direct*, *indirect*, or *disconnected*.
2. **Apply edit**: Toggle the track based on its current state (add if missing, remove if present) to align with the goal.
3. **Iterative connectivity**: If disconnected, prioritize adding tracks that directly connect the pair or bridge through intermediate stations.

### Adaptation Rule
When rule deviations occur (e.g., unexpected track toggles), focus on goal-aligned edits: add tracks that reduce disconnections or create direct paths for inspection pairs.

Always verify the inspection pair's pre-action relationship using the provided mapping.
