---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Track Associations
- K1 (AB): Modify only track AB
- K2 (CD): Modify only track CD
- K3 (BE): Modify only track BE

### Action Scope
- Verify track presence before adding/removing
- Actions apply strictly to the inspection pair's track
- Do not generalize effects to unrelated tracks

### State Validation Steps
1. Identify the inspection pair (e.g., K3 → BE)
2. Check if the track between the pair's stations exists
3. Add the track if missing, remove it if present
4. Only modify the track between the inspection pair's stations

### Goal-Oriented Track Modifications
Prioritize adding tracks present in the goal state and removing tracks not needed, even if they are not directly tied to the inspection pair. Focus on the final required configuration to ensure efficiency.

### Systematic Inspection Pair Handling
Methodically address each inspection pair (e.g., AB, CD, BE) by directly modifying the track associated with the key. Use inspection pairs as guides but verify against the goal state beyond literal pairs.

### Iterative Refinement
Break goals into steps: remove non-goal tracks first, then add required connections. Use critical pairs (K2: CD, K3: BE) for direct adjustments and reuse keys sequentially.

### Budget Awareness
- Prioritize adding tracks that directly contribute to the goal within the action budget
- Avoid redundant track additions that don't advance the goal

### State Verification
- Check if inspection pairs have direct/indirect connections post-action
- Validate all required tracks are present, no redundancies exist, and indirect routes support the goal

### Track Prioritization
- Add required tracks (e.g., CD, BE) directly if they're part of the goal
- Remove redundant connections (e.g., AB) that don't contribute to connectivity

### State-Dependent Effects
- Button actions may alter tracks beyond inspection pairs based on current connectivity
- Always verify the map's state before pressing to ensure accurate adjustments
