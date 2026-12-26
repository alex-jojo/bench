# Complete skill directory

## File SKILL.md

---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Enforcement
- **Only the assigned inspection pair's track may be modified** (e.g., K1 affects AB, K2 affects CD, K3 affects BE). All other tracks remain unchanged.
- **Verify the current state** of the inspection pair's track before modifying it: if present, remove it; if absent, add it.
- **Do not alter any tracks outside the inspection pair** under any circumstances.

### Toggle Logic
1. Check if the target track (from inspection_pairs) exists in the before state:
   - If absent: ADD it
   - If present: REMOVE it
2. Only modify the track specified by the button's inspection_pairs mapping.
3. Never add/remove tracks outside the assigned pair for the pressed button.

### Validation Checkpoints
After each action:
1. Verify the modified track matches the button's inspection_pairs
2. Confirm the track's presence/absence in the before state dictated the toggle direction
3. Ensure no other tracks were added/removed besides the target pair

### Direct/Indirect Relationship Rules
- When the inspection pair has a direct track (e.g., AB exists), pressing the button **removes that specific track**.
- When the inspection pair has no direct track but is connected via other stations (indirect), pressing the button **adds the inspection pair's track**.
- Actions must only modify the inspection pair's track (e.g., CD for K2). Do not alter unrelated tracks like BD or AB when K2 is pressed.

### Goal Feasibility Check
Before attempting transitions, verify all goal tracks are part of the available inspection pairs. Tracks not in {AB, CD, BE} (e.g., AC) are unattainable and should be flagged as impossible.

### Avoid Critical Track Removal
Do not remove tracks (e.g., AB) that are part of the goal state unless absolutely necessary, as this may create disconnected states.

### Consistent Button Behavior
The same button must apply its effect (add/remove) to its assigned pair across all states. Inconsistent application (e.g., K3 modifying BE in one step but AC in another) violates the rule.

### Actionable Strategies
1. **Remove non-goal tracks systematically**: Prioritize removing tracks not present in the goal state (e.g., BE, BD, AD) to simplify the map.
2. **Add goal-specific tracks when disconnected**: If the inspection pair is disconnected, add tracks directly from the goal state (e.g., AC, DE).
3. **Use inspection pair relationships**: Classify the inspection pair as direct/indirect/disconnected, then decide to add/remove tracks accordingly (e.g., remove BE when direct, add DE when indirectly connected via AE).

### Iterative Toggle Workflow
Use the same key to first remove interfering tracks (e.g., K3 removing BE) and later add goal tracks (e.g., K3 adding DE). This two-step process ensures clean slate construction.

### Reference: Detailed Case Studies
See [references/transition-evidence-H08.md](references/transition-evidence-H08.md) for examples of track toggling, non-pair modifications, and context-dependent removals.

### Reference
For detailed examples of these strategies in action, see [references/transition-examples.md](references/transition-examples.md)


## File references/transition-evidence-H08.md

---
name: H08-case-study
description: Detailed analysis of H08 success patterns
---

## H08 Track Toggle Examples

### K1 (AB) in Step 1
- **Before**: AB was disconnected (no direct track)
- **Action**: Press K1 (AB)
- **After**: AB track added (direct connection)
- **Pattern**: Indirect → Direct (track added)

### K1 (AB) in Step 5
- **Before**: AB was directly connected
- **Action**: Press K1 (AB)
- **After**: AB track removed
- **Pattern**: Direct → Indirect (track removed)

## Non-Inspection Pair Modification
- **Action**: Press K1 (AB) in Step 2
- **Effect**: CE track added (unrelated to AB)
- **Implication**: Button press effects are not strictly limited to inspection pairs

## Context-Dependent Removal
- **Action**: Press K2 (CD) in Step 3
- **Effect**: BD track removed (not part of CD inspection pair)
- **Implication**: Removal depends on network state (e.g., redundancy or indirect connections)

## File references/transition-examples.md

---
name: transition-examples
description: Detailed examples of successful state transitions
---

## Example 1: Removing Non-Goal Tracks
**Before**: Tracks BE, BD, AD present  
**Action**: Remove BE, BD, AD (not in goal state)  
**After**: Simplified map aligns with goal state.

## Example 2: Adding Goal-Specific Tracks
**Before**: Inspection pair BE is disconnected  
**Action**: Add AC and DE (from goal state)  
**After**: BE becomes indirectly connected via AE.

## Example 3: Using Inspection Pair Relationships
**Before**: Inspection pair BE is direct (track BE exists)  
**Action**: Remove BE (to match goal state)  
**After**: BE is disconnected, prompting addition of DE via AE.

