# Complete skill directory

## File SKILL.md

---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Pre-Press Relationship Verification
1. For each inspection pair (e.g., K1: AB, K2: CD, K3: BE), determine the pre-press relationship (direct, indirect, disconnected) based on current track state.
2. Apply the same edit (add/remove) for the same button and relationship as per the rule: 'the same button and relationship always select the same edit'.
3. For disconnected pairs, **always add a track** to connect the stations.
4. For indirect pairs, ensure the track exists through other stations.

### Track Existence Check
Before applying an edit, verify if the target track already exists. If present, the button press has no effect.

### Button-Track Mapping
- K1 (AB): Target track AB
- K2 (CD): Target track CD
- K3 (BE): Target track BE

### Relationship Handling
- **Direct**: Add track if no alternative route exists.
- **Indirect**: Maintain existing tracks if stations are connected via other stations.
- **Disconnected**: Add track to establish a connection if no path exists.

### Iterative Adjustments
Make incremental changes (e.g., remove one track at a time) to build the goal state step-by-step.

### K3 (BE) Specific Rules
- If B-E is direct, add BE.
- If disconnected, add BE.
- Never remove BE when it's present.

### Track Prioritization
- Remove non-goal tracks first (e.g., BE, AD) before adding new ones.
- Add tracks in sequence toward the goal (e.g., DE → CD → AC).

### Validation
After applying an edit:
1. Confirm the track was modified as expected.
2. Check if the state meets the goal criteria.
3. Document any unresolved effects from the transition.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Relationship Determination
- **Direct**: Track exists between stations (e.g., AB).
- **Indirect**: Stations connected via other stations (e.g., BE via B-C-D-E).
- **Disconnected**: No path connects stations.

### Action Consistency
- If a button/relationship pair was previously used to add a track, it must be used again for the same pair.
- Always add tracks for disconnected pairs, never remove non-existent ones.

### Example: K3 (BE)
- If pre-press is indirect (connected via B), add BE.
- If pre-press is disconnected, add BE.
- Never remove BE if it doesn't exist.

### Iterative Adjustment
Use multiple button presses to gradually build the goal state through incremental changes.

