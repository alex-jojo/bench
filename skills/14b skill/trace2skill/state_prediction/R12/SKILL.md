# Complete skill directory

## File SKILL.md

---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Pair Targeting
- **Only modify the track pair explicitly defined in inspection_pairs for the pressed button.**
- K1 affects AB, K2 affects CD, K3 affects BE. No exceptions.
- **Validation Check**: Before applying a change, verify the modification directly affects the inspection pair. For example, pressing K3 must add/remove BE, not BD or AD.
- **Invalid**: Any modification to tracks outside the assigned pair (e.g., adding AE when K1 is pressed).

### Connection Status Handling
- **Disconnected**: Pressing the button adds a direct track between the inspection pair (e.g., AB when A and B have no connection).\n- **Indirectly Connected**: Pressing the button adds a direct track between the inspection pair (e.g., AB when A and B are connected via other stations).\n- **Directly Connected**: Pressing the button removes a redundant track not part of the inspection pair (e.g., CE when AB exists).\n- **Isolated Station Priority**: If either station in the inspection pair is isolated, the system may add a track connecting it to any existing node instead of the inspection pair itself (e.g., K1 adding AE instead of AB).

### State-Specific Transition Logic
1. **Direct Connection**: If the inspection pair has a direct track, pressing the button toggles that track (removes it if present). Additionally, consider removing unrelated tracks that contribute to indirect connectivity elsewhere.
2. **Indirect Connection**: If the pair is connected through other stations, pressing the button adds a direct track between them and may remove unrelated tracks not involving the pair.
3. **Disconnected**: If no route exists, pressing the button adds the direct track between the pair.

### Goal-State Alignment Rules
- **Verify Goal Track Status Before Removal**: Before removing a track via a button press, explicitly check if it exists in the goal state. Only remove it if explicitly required by the goal (e.g., if present in `before` but absent in `after`).
- **Avoid Adding Non-Goal Tracks**: Do not add tracks not present in the goal state. Such additions increase complexity and risk errors (e.g., BD in step 6). Only modify tracks explicitly referenced in `inspection_pairs` or required by the goal.
- **Final State Precision**: The final state must match the goal exactly. Any tracks not in the goal (e.g., CD) must be excluded, even if they appear in intermediate steps.

### Toggle Logic Validation
- Add the track if it is absent in the before state; remove it if present. In step 4, CD should have been re-added after being removed in step 1.

### Strategic Track Modifications
- **Remove Non-Goal Tracks First**: Eliminate tracks not in the goal state (e.g., BE, CE) to simplify the map and align with the target configuration.\n- **Add Goal Tracks Last**: Preserve goal tracks by adding them in the final step to prevent overwriting.\n- **Indirect Track Modifications**: Buttons may modify tracks connected to either station in their inspection pair (e.g., K3 (BE) can add BD or AD). Always check if the target track shares a station with the inspection pair.\n- **Experiment with Buttons**: If a goal track isn't tied to an inspection pair, test buttons that share a station with the target track (e.g., K3 for BD via station B).\n- **Strategic Infrastructure**: For directly connected pairs, button presses may add unrelated tracks (e.g., K3 adding AD when BE exists) to support future steps.

### Action Outcome Verification
After pressing a button, explicitly verify:
- The assigned track is the only one modified
- The modification matches the toggle logic (add if absent, remove if present)
- No unrelated tracks (e.g., AD, DE) were altered

### Validation Checkpoints
After each action, confirm:
1. Only the assigned pair was modified.
2. No goal-required tracks were removed.
3. Toggle logic matched the before state.

See [references/transition-rules.md](references/transition-rules.md) for detailed examples of state transitions and edge cases.


## File references/transition-rules.md

---
name: transition-rules-examples
description: Detailed examples of state transitions for inspection pairs
---

## Transition Rule Examples

### Example 1: Direct Connection (K1: AB)
**Pre-state**: AB is direct, BE is indirect via A.  
**Action**: Press K1 (AB).  
**Effect**: Removes BE (unrelated track contributing to indirect connectivity).

### Example 2: Indirect Connection (K2: CD)
**Pre-state**: C connected to D via E.  
**Action**: Press K2 (CD).  
**Effect**: Adds direct track CD, bypassing the indirect route.

### Example 3: Disconnected (K3: BE)
**Pre-state**: B and E are disconnected.  
**Action**: Press K3 (BE).  
**Effect**: Adds direct track BE, completing the connection.

## Edge Case: Redundant Track Removal
If a track exists that is not part of the inspection pair but is redundant (e.g., CE in H05), pressing any button may remove it if it simplifies the map toward the goal.

