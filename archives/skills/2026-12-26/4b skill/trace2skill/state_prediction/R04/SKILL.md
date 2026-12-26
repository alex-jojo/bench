---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Targeting
- Always modify the track directly connecting the inspection pair's stations (e.g., K1=AB → AB, K2=CD → CD, K3=BE → BE)
- For indirect relationships, add the direct track between the pair
- Never alter tracks unrelated to the inspection pair
- For K2 (CD/BE), only modify tracks involving CD or BE. Never remove tracks like AC or CE not in the pair

### Relationship Classification
Classify each pair as direct (track exists), indirect (connected via others), or disconnected (no route) before edits

### Key Strategies
- Verify track existence before adding/removing
- Prioritize direct tracks between key stations (e.g., AB, CD)
- Resolve disconnected pairs by adding required tracks
- Remove redundant tracks not in the final goal state
- Use dynamic button adjustments: same button may add/remove tracks based on network state
- After each action, check final state against goal to ensure all added tracks are required
