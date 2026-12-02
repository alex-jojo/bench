---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

Always verify track existence before removal actions. For button K1-K3:
- If track exists, apply action (add/remove)
- If track doesn't exist, no change

Each key in inspection_pairs corresponds to a single track. Pressing a key must add/remove **only** the track explicitly defined in the pair (e.g., K1: AB, K2: CD, K3: BE). Do not associate keys with other tracks.

When modifying a track:
1. Verify the key's designated track from inspection_pairs
2. Only alter the track directly associated with the key
3. If removal is needed, confirm it's part of the goal state
4. Avoid removing tracks that are critical to connecting goal stations

Before applying any action:
1. Verify the track corresponding to the key pair exists in the current state. Removing a non-existent track has no effect.
2. When adding/removing a track, only modify the track directly specified by the key pair (e.g., K1: AB). Do not alter other tracks.
3. If the action is a removal, ensure the track is present; otherwise, the action has no effect.

### Key Behavior Patterns
- Direct removal: Pressing a key for a connected pair removes the direct track
- Indirect addition: Key presses may create new tracks not directly associated
- No effect: Keys for disconnected pairs have no impact

### Track Edit Priority
- Add tracks explicitly required in the goal state
- Remove tracks not present in the goal state
- Verify track additions/removals against the goal configuration

### Key Strategies for Success
- **Prioritize goal-related connections**: Always add/remove tracks that directly affect stations in the goal (e.g., AE, BE) before non-goal tracks.
- **Remove redundant tracks**: Eliminate connections that do not contribute to the goal's required structure (e.g., AB, CD) to simplify the network.
- **Check connection type**: For each inspection pair, verify if the action creates a direct, indirect, or disconnected relationship after the change.
- **Consistency with inspection pairs**: Ensure edits align with the fixed mapping (K1: AB, K2: CD, K3: BE) for predictable outcomes

### Step 1: Test Button Effects
Press each button sequentially to observe track additions/removals. Record which tracks change state.

### Step 2: Classify Pairs
For each inspection_pair:
1. Check if stations are directly connected (track exists)
2. If not, verify if they're connected via other stations
3. If neither, mark as disconnected

### Step 3: Prioritize Removals
Remove tracks not part of the goal's required connections to simplify the map and focus on critical pathways.

### Step 4: Strategic Additions
Add required tracks step-by-step, focusing on critical connections like AD/AE in the success case.

### Validation Check
After each action:
- Confirm the track list matches the goal state
- Ensure no redundant tracks exist
- Verify all inspection_pairs are correctly classified
