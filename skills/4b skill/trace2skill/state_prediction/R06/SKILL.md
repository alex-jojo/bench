# Complete skill directory

## File SKILL.md

---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Track and Button Constraints
1. **Track Existence Check**: Before modifying a track, verify its presence in the before state. Removing a non-existent track has no effect.
2. **Button Key Mapping**: Pressing KX always modifies the track pair specified in inspection_pairs (e.g., K2 → CD). Do not alter unrelated tracks.
3. **Direct Toggling**: Only modify the track between the two stations in the key's inspection_pair (e.g., K1=AB toggles AB).
4. **No Cross-Modifications**: Avoid altering tracks unrelated to the key's pair (e.g., K2=CD must only affect CD, not BC).
5. **State Validation**: After applying an action, ensure all track changes align with the current track list. Invalid transitions (e.g., removing non-existent tracks) must be corrected.

### Key-Driven Track Toggling
For each key (K1, K2, K3): toggle the track of its pair (AB, CD, BE) - add if absent, remove if present. This ensures direct control over the specified track.

### Prioritize Goal Tracks
Always prioritize adding tracks explicitly required by the goal state, even if it requires removing existing connections. For example, remove BE to later re-add it when needed for connectivity.

### Connectivity Prioritization
When adjusting tracks, prioritize adding bridges (e.g., DE, BC) to maintain connectivity between stations. Add tracks that bridge existing components (e.g., DE connects AD/AE via CD) to achieve the goal more efficiently.

### State Analysis
Always check if the key pair's track exists before the action. If absent, add it; if present, remove it. Analyze the current map state to determine the action's impact on connectivity.

### Track Removal
Consistently remove tracks no longer needed for the goal, regardless of their initial presence.


## File references

## transition-rule-evidence.md

### Correct Track Association
- K1 → AB
- K2 → CD
- K3 → BE

### Valid Transition Example
Press K1 (AB): Add track AB if not present
Press K3 (BE): Remove BE only if it exists

### Invalid Transition
Removing CD when it doesn't exist in initial state

