# Complete skill directory

## File SKILL.md

---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Button-Track Mapping
- **Verify assigned pair first**: Before modifying any track, confirm the button's assigned pair (e.g., K3 → BE) using `inspection_pairs`. Only the explicitly assigned pair may be toggled.
- **No off-target modifications**: Adding/removing tracks outside the assigned pair (e.g., AD for K3) is invalid. Example: K2 (CD) must only affect CD, not BC.
- **Goal track persistence**: Once a track is added to meet a goal (e.g., BE in step 5), it must remain present unless the action explicitly targets its removal.

### Toggle Logic
- **Single-track modification**: Each button press must alter only the assigned pair’s track (e.g., K1 → AB, K2 → CD, K3 → BE). No other tracks may be added or removed.
- **Toggle logic**: Check if the assigned track exists in the before state:
   - If absent: Add it to the after state.
   - If present: Remove it from the after state.
- **Validation step**: After applying the action, verify that exactly one track (the assigned pair) has changed state (added/removed) and all other tracks remain unchanged.

### Core Transition Rules Based on Inspection Pair Relationship
1. **Direct Track Toggle**: Pressing a button corresponding to an inspection pair adds/removes the direct track between them based on their pre-action connectivity. If directly connected, press removes it; if disconnected, press adds it (e.g., K1 adding AB when disconnected, removing AE when AB was direct).
2. **Indirect Connection Handling**: For indirectly connected pairs, the system may add tracks adjacent to one of the pair’s stations (e.g., K1 adding BD when AB was indirectly connected via other stations). It may also remove tracks contributing to indirect paths (e.g., K2 removing DE from C-E-D route).
3. **Map-Wide Effects**: Button presses may modify tracks outside the inspection pair (e.g., K3 adding AC while inspecting BE). Always verify the full map state, not just the inspection pair.

### State-Dependent Modification Strategies
- **Connectivity Evaluation**: Before modifying tracks, assess the entire map’s connectivity. A button press may remove/add tracks outside its inspection pair based on current state relationships (e.g., K2 removing DE when CD was redundant).
- **Iterative Addition**: Repeated presses on the same button can sequentially add multiple tracks. The same inspection pair (e.g., K3: BE) may add different tracks (BE → AC) depending on the state’s evolving needs.
- **Goal-Aligned Removal**: Prioritize removing tracks that block goal-specific additions. Early removal of CD/DE in H14 created space for later BC/BD additions.
- **Leverage Existing Connections**: When inspection pairs are disconnected, add tracks bridging to existing nodes (e.g., K2 adding BC to connect C→B→D). This creates indirect pathways even without direct inspection pair modification.

### Dynamic Button Behavior
Subsequent presses of the same button produce effects based on the inspection pair’s updated connectivity status (e.g., K2 (CD) removed CD first, then DE after CD became indirect).

- See [transition-rule-evidence](references/transition-rule-evidence.md) for examples of correct/incorrect button applications


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Examples of correct/incorrect button application based on inspection_pairs
---

## Correct Applications

### K2 (CD) Toggle
**Before**: No CD track  
**Action**: K2 pressed  
**After**: CD added (no other changes)

**Before**: CD present  
**Action**: K2 pressed  
**After**: CD removed (no other changes)

### K3 (BE) Toggle
**Before**: BE absent  
**Action**: K3 pressed  
**After**: BE added (no other changes)

**Before**: BE present  
**Action**: K3 pressed  
**After**: BE removed (no other changes)

## Incorrect Applications

### K2 Misapplication
**Before**: No CD track  
**Action**: K2 pressed  
**After**: BC added (violates exact pair enforcement)

### K3 Misapplication
**Before**: BE present  
**Action**: K3 pressed  
**After**: BE retained and AC added (violates toggle logic and cross-pair interference rules)

