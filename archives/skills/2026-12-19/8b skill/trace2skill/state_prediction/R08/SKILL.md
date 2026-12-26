---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Verification & Constraints
1. **Exact Track Toggling**: Buttons (K1-K3) exclusively toggle their inspection pair track (e.g., K3 toggles BE). Verify the target track matches the inspection pair's exact station pair (AB, CD, BE).
2. **Pre-Press Relationship Check**: Classify the inspection pair's current state as direct/indirect/disconnected. This determines whether the action creates/removes a track.
3. **Isolate Edits**: Only modify the inspection pair's track; preserve all other tracks. Validate no extraneous tracks (e.g., AC, AD) are altered.
4. **Post-Action Validation**: Confirm the inspection pair's relationship aligns with the action's effect. Ensure no unrelated tracks changed (e.g., K3 affects BE, not CD or AD).
5. **Track Existence Warning**: Removing a non-existent track or editing unrelated connections invalidates transitions. Always verify target track's state before toggling.

### Button-Track Localization
- **K1 (AB)**: Only modifies AB. Example: If AB exists, pressing K1 removes it; if absent, it adds it. Other tracks (like BD) remain unchanged.
- **K2 (CD)**: Only modifies CD. Example: Pressing K2 toggles CD's presence without affecting AC or CE.
- **K3 (BE)**: Only modifies BE. Example: Pressing K3 toggles BE's presence without altering AC or BD.

### Track Presence Check
Before toggling, verify the target track's current existence. Buttons add/remove tracks only if absent/present, respectively. Never assume track presence.

### Goal Alignment
Prioritize maintaining tracks explicitly required by the goal (e.g., BD, CD). Avoid adding/removing tracks not in the goal state to conserve budget and ensure progress.

### Key Strategies
- **Button Consistency**: Buttons reliably toggle specific tracks (e.g., K1 toggles AB). Assume consistent behavior across states.
- **Remove Redundant Tracks First**: Eliminate non-essential tracks to simplify the network and avoid conflicts. Prioritize tracks not required by the goal.
- **State-Driven Edits**: Analyze the current map state to determine edits. Button effects depend on existing tracks and pre-press relationships (direct/indirect/disconnected).

### Iterative Refinement
- **Prioritize Goal-Required Tracks**: Target tracks explicitly needed in the goal state, even if not directly linked to the inspection pair (e.g., K2 added AC for a goal connection).
- **Handle Indirect Relationships**: The same button can affect non-inspection-pair tracks (e.g., K1 removed BD indirectly).
- **Sequential Adjustments**: Use multiple button presses to incrementally build the goal state, verifying each step's impact on connectivity.

### Validation Check
After each edit, verify: Does the inspection pair's relationship match the action's intended effect? Resolve conflicts by checking all possible routes.
