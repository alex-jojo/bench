# Complete skill directory

## File SKILL.md

---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Toggle Behavior
Buttons toggle track presence (add if absent, remove if present). Always check the current state before pressing a button.

### Goal Track Validation
After any action that modifies tracks, explicitly verify:
- Only the button's assigned pair was modified (e.g., K2 → CD only)
- All goal tracks are present unless intentionally removed
- Tracks not in inspection_pairs (e.g., DE) are unattainable

### Direct/Indirect Connection Rules
- **Direct Connection**: If the inspection pair has a direct track (e.g., AB for K1), pressing the button removes it. If disconnected (no route exists), the button adds a direct track.
- **Indirect Connection**: When connected via intermediate stations (e.g., BE via C), pressing the button removes one track from the indirect path. Adding a track between a disconnected pair and an intermediate station (e.g., CE for BE) creates an indirect connection. Always verify if the removed track is part of any indirect route.
- **Multi-Step Requirement**: Achieving a direct connection for indirectly connected pairs may require multiple button presses and intermediate steps.

### Goal-Aligned Modification Strategy
1. **Prioritize Goal Tracks**: Add tracks present in the goal state first (e.g., BE for K3, AB for K1). This accelerates progress toward completion.
2. **Remove Non-Goal Tracks**: Eliminate tracks not required for the goal state (e.g., AE in step 5) to reduce conflicts for subsequent additions (e.g., DE in step 7).
3. **Phased Approach**: Implement track modifications in stages—remove non-goal tracks before adding required ones to maintain clarity.

### Dynamic State-Dependent Edits
The same button can toggle different tracks based on the current state. For example, K2 (CD) removed AE in one context but added BC in another. Always assess the pre-action state to determine the edit's effect.

### Goal-State Alignment & Validation
1. **Goal-State Alignment**: Compare current state to goal state. Add tracks present in the goal but missing now; remove tracks absent in the goal.
2. **Validation Check**: After each action, verify added tracks exist in the goal state and removed tracks do not.
3. **Button Flexibility**: Buttons can modify any track (not just their assigned pair). Use this to prioritize goal-state alignment.

### Track Removal Strategy
- **Obsolescence Removal**: Remove tracks not in the goal state (e.g., AE, CD) to simplify the map.
- **Iterative Redundant Removal**: Repeatedly remove indirect connections (e.g., CD, BD) blocking the goal state.

### Indirect Connectivity via Other Stations
Button presses may add tracks connecting one station from the inspection pair to stations outside the pair (e.g., K3 (BE) adding CE). This creates indirect routes and should be considered when evaluating connectivity changes.

### Toggle Pair Mechanics
- **Toggle Pair Tracks**: Pressing a button (e.g., K3: BE) adds the track if absent and removes it if present.
- **Add Complementary Tracks**: Pressing a button can add unrelated tracks (e.g., DE) if required to complete the goal.

See [references/toggle-examples.md](references/toggle-examples.md) for visual examples of correct and incorrect transitions involving K1, K2, and K3.

See [references/transition-strategies.md](references/transition-strategies.md) for detailed examples of track modification strategies and button usage beyond assigned pairs.


## Key-to-Track Association Rules
- **K1** must exclusively target track **AB**. Do not confuse with AC, AE, or other pairs.
- **K2** must exclusively target track **CD**. Do not modify BC, AE, or other pairs.
- **K3** must exclusively target track **BE**. Do not alter CE or other combinations.

## Validation Checkpoints
- [ ] Confirm the pressed button's assigned track pair (e.g., K3 → BE)
- [ ] Verify the target track's presence/absence in the `before` state
- [ ] Apply toggle (add if absent, remove if present)
- [ ] Ensure no other tracks are modified
- [ ] Cross-check final state against these rules


## Track Modification Rules

1. **Strict Button-Track Mapping**: Only the track pair assigned to the pressed button (per inspection_pairs) may be modified. For example: K1 → AB, K2 → CD, K3 → BE. Do not modify unrelated tracks.
2. **Toggle Logic**: Check if the target track exists in the current state. If absent, add it; if present, remove it. Do not assume initial state.
3. **Isolation**: Each button press must exclusively affect its assigned track pair. No cascading or indirect modifications are allowed.
4. **Goal-Critical Preservation**: If a track is required in the goal state, ensure it is not removed unless explicitly part of the inspection pair for the current action.
5. **Verification**: After modification, confirm: (a) the target track is toggled, and (b) all other tracks remain unchanged.


## Strict Button-Track Mapping

1. **Verify inspection_pairs first**: Confirm the button's assigned pair using the `inspection_pairs` mapping (e.g., K1 → AB, K3 → BE). Do not assume or infer pairs.
2. **Toggle only the assigned pair**: A button press affects only the track pair explicitly defined in inspection_pairs. If the pair exists in the before state, remove it; if absent, add it. No other tracks may be modified.
3. **Check for consistency**: Repeated presses of the same button must toggle the same pair (e.g., K1 must always affect AB).


## File references/toggle-examples.md

---
name: toggle-examples
description: Examples of correct and incorrect button-track transitions
---

## Correct Transitions

### K1 (AB) Toggle
- **Before**: No AB → **After**: Add AB  
- **Before**: AB exists → **After**: Remove AB  

### K2 (CD) Toggle
- **Before**: No CD → **After**: Add CD  
- **Before**: CD exists → **After**: Remove CD  

### K3 (BE) Toggle
- **Before**: No BE → **After**: Add BE  
- **Before**: BE exists → **After**: Remove BE  

## Incorrect Transitions (Avoid)
- K1 (AB) modifying AC or DE  
- K2 (CD) modifying BC or AE  
- K3 (BE) modifying CE or other pairs  
- Adding/removing tracks not in inspection_pairs

## File references/transition-strategies.md

---
name: transition-strategies
description: Detailed examples of track modification strategies
---

## Track Modification Strategies

### Adding Tracks
- **Example**: In instance H10, CE, BC, and BE were added because they existed in the goal state but were missing initially.
- **Rule**: Only add tracks that are present in the goal state.

### Removing Tracks
- **Example**: In instance H10, AC was removed because it was absent from the goal state.
- **Rule**: Remove tracks that are not in the goal state to avoid obstacles.

### Button Flexibility
- **Observation**: K3 (assigned to BE) was used to add CE and later BE, showing buttons can modify any track.
- **Strategy**: Use buttons to address the most critical mismatch between current and goal states, regardless of their assigned pair.

