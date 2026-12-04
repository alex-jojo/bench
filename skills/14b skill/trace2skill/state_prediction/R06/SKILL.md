---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Inspection Pair Enforcement
- **Only the track in the button's inspection pair may be modified** (e.g., K1 affects AB, K2 affects CD, K3 affects BE). No other tracks may be added/removed.
- **Verify the inspection pair before acting**: Cross-reference the button's assigned pair (from `inspection_pairs`) with the track being modified.

### Toggle Logic
- **State-dependent toggle**: If the track in the inspection pair exists in the current state, pressing the button removes it; if absent, pressing adds it. This must be applied consistently across all states.
- **Button-specific examples**:
  - K1 (AB): Add AB if absent, remove AB if present
  - K2 (CD): Add CD if absent, remove CD if present
  - K3 (BE): Add BE if absent, remove BE if present
- **Double-press behavior**: Pressing the same button twice toggles the track twice (even = absent, odd = present)
- **Isolation enforcement**: Modifications must be strictly limited to the assigned pair (e.g., K2→CD only, not DE or AC)

### Classification-Specific Actions
1. **Disconnected pairs**: Always add the inspection pair's track if it exists in the goal state.
2. **Indirect pairs**: Add a track that creates a direct connection between the pair (e.g., adding AB if connected via C). If indirect paths exist in the current state, remove one of those path tracks (e.g., removing AC when C-D are connected via A).
3. **Direct pairs**: Remove the track if it is not present in the goal state.

### Strategic Extensions
- **Goal-Specific Tracks**: Add tracks present in the goal state but missing in the current state (e.g., adding BE via K3 when BE is in the goal).
- **Network Expansion**: When a pair is directly connected, add tracks that extend the network to other stations (e.g., adding BC when CD is connected).

### Core Strategies
1. **Prioritize Goal Tracks**: Add tracks directly connected to the goal state early (e.g., AB if it's a goal track). Remove tracks not in the goal state (e.g., AE, BE) to simplify the map.
2. **Iterative Editing**: Remove extraneous tracks first, then add required tracks to avoid conflicts.
3. **Sequential Button Use**: Apply buttons in sequence for multi-step edits, monitoring cumulative effects.
4. **Intermediate Steps**: Add intermediate tracks (e.g., BC) when direct modifications alone cannot achieve the goal.

### Verification Checkpoints
- Before pressing a button, classify the inspection pair's relationship in the current state (direct/indirect/disconnected).
- Compare the inspection pair's track presence in the goal state to decide add/remove actions.
- Validate that the action aligns with the observed transition patterns in success records (e.g., adding AB in H18 contributed directly to success).
- After each edit, check alignment with the goal state and ensure no unintended tracks were modified.
