---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Track Existence & Inspection Pair Rules
1. **Verify Track Presence**: Confirm the exact track defined by the inspection pair (e.g., AB for K1) exists in the pre-press state. If present, remove it; if absent, add it.
2. **Inspection Pair Alignment**: Map K1:AB, K2:CD, K3:BE to their respective tracks. Misalignment causes invalid edits.
3. **Relationship Verification**: For the inspection pair, determine if they are direct/indirect/disconnected before editing.

### Edit Strategy
- **Disconnected**: Add a direct track between the stations.
- **Indirect**: Add a track that creates a new connection.
- **Redundant**: Remove tracks not critical to the goal.

### Goal Prioritization
Focus on adding tracks explicitly required in the goal state (e.g., BD, BE, AC). Remove non-goal tracks to simplify the map.

### Button Consistency
The same button and relationship always select the same track, ensuring predictable outcomes.

### Iterative Refinement
Build the network step-by-step: add disconnected tracks first, then remove non-goal tracks in subsequent steps.

### Reference: Track Validation
When editing an inspection pair:
1. Check if the track exists in the current state.
2. Ensure edits only affect the inspection pair's stations (e.g., BE for K3).
3. Avoid unrelated edits like DE.
