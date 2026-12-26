# Complete skill directory

## File SKILL.md

---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Toggle Behavior for Inspection Pairs
Each button press strictly toggles the presence of the assigned track (e.g., K1→AB, K2→CD, K3→BE):
1. Add the track if absent in the 'before' state
2. Remove the track if present in the 'before' state
3. No other tracks may be modified during this operation

### Strict Track Pair Isolation
- Only the assigned pair from inspection_pairs may be modified (e.g., K2 modifies CD, not BD or DE)
- Verify modifications against inspection_pairs mapping before applying changes
- Example: Pressing K1 must affect AB only (add/remove AB; leave AE/DE unchanged)

### Validation Requirements
- After toggling, compare 'before' and 'after' states to ensure:
  ✓ Only the target track's presence changed
  ✓ No unrelated tracks were added/removed
- Pre-action verification: Check the target track's state in 'before' to determine toggle action

### Goal Track Prioritization
- In final steps, explicitly check if all goal-specific tracks (e.g., BE) are present
- If absent, prioritize adding them via their assigned button

### Goal-State Validation Rules
1. **Goal-State Check**: Before pressing a button, verify if its inspection pair track is present in the goal state.
2. **Addition Rule**: If the inspection pair track is absent in the before state but required in the goal, pressing the button adds it.
3. **Removal Rule**: If the inspection pair track is present in the before state but not in the goal, pressing the button removes it.
4. **Iterative Pressing**: For complex goals, press buttons associated with goal tracks repeatedly to ensure all required tracks are added, even if intermediate steps toggle other tracks.

### Action-Specific Transition Rules
- **Direct Connection Rule**: If the button's assigned pair (e.g., AB for K1) has no direct track, pressing the button adds the direct track between them. (Observed in H10 step 3)
- **Redundancy Removal Rule**: If the button's assigned pair is already directly connected, pressing the button removes the track. (Observed in H10 step 1 and step 6)
- **Indirect Connectivity Rule**: If the button's assigned pair is indirectly connected, pressing the button adds a track that improves connectivity through other stations. (Observed in H10 step 2 and step 5)

### Track Pruning and Simplification
- **Prune Non-Goal Tracks**: Remove tracks not present in the goal state (e.g., AD) early to avoid conflicts during subsequent additions. This clears space for necessary tracks like BD or DE.
- **Indirect Connection Strategy**: When the assigned pair has no direct track, adding a track involving one of their stations (e.g., BD for CD pair) can indirectly connect them through intermediate stations.

See [references/transition-rules.md](references/transition-rules.md) for detailed examples of goal-state validation and track toggling patterns.

## Strategic Workflow Guidelines
- **Direct Track Manipulation**: Prioritize adding/removing inspection pair tracks (e.g., AB via K1) as they directly contribute to goal states.
- **Non-Goal Track Removal**: Remove tracks not present in the goal state early to simplify the map and reduce interference.
- **Sequential Button Press Strategy**: Use different buttons in sequence (e.g., K3 → K1 → K2) to incrementally build goal states.
- **Progress Validation**: After each action, verify the state moves closer to the goal state.

## Button-Specific Track Toggle

- Each button press affects **only** the track pair assigned to that button (e.g., K1 → AB, K2 → CD, K3 → BE). No other tracks may be modified.
- **Toggle logic**: Check if the assigned track exists in the `before` state:
  - If absent: Add it (e.g., K3 adds BE if BE is not present)
  - If present: Remove it (e.g., K3 removes BE if BE is present)
- **Verification Checklist**:
  1. Cross-reference the button's assigned pair from `inspection_pairs`
  2. Confirm the action (add/remove) applies **only** to that pair
  3. Ensure all other tracks remain unchanged unless explicitly targeted
- **Critical constraint**: Do not alter any other tracks when pressing a button. Verify the inspection pair matches the button before making changes.


## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed examples of track addition/removal based on goal-state validation
---

## Transition Rule Examples

### Example 1: Adding a Goal Track
**Before**: No AB track  
**Goal**: AB is required  
**Action**: Press K1 (AB pair)  
**Result**: AB is added  

### Example 2: Removing a Non-Goal Track
**Before**: CD is present  
**Goal**: CD is not required  
**Action**: Press K2 (CD pair)  
**Result**: CD is removed  

### Example 3: Iterative Pressing for Multiple Goals
**Before**: Missing BE and AB  
**Goal**: Requires BE and AB  
**Actions**: Press K3 (BE) → Press K1 (AB)  
**Result**: Both BE and AB are added sequentially

