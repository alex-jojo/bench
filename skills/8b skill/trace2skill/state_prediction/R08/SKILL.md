# Complete skill directory

## File SKILL.md

---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Constraints
1. **Verify pre-action state**: Confirm the current presence/absence of the assigned track before applying changes.
2. **Track isolation**: Each button press only modifies the track between its assigned pair (e.g., K3 modifies BE, not AD/CD).
3. **State-dependent toggling**: Add/remove the assigned track based on its current state, not other tracks.

### Validation Checklist
- **Verify Button-Track Mapping**: Confirm the button press toggles *only* the track specified in `inspection_pairs` (e.g., K2 must toggle CD, not BC or AC).
- **Avoid Extra Track Additions**: Ensure no tracks outside the goal state are added (e.g., AC is invalid if the goal tracks are AB, CD, DE).
- **Confirm Toggle Effectiveness**: After each press, validate the track’s presence/absence matches the expected toggle (e.g., AB must be removed when K1 is pressed if it exists).

### Button Toggle Rule
Each button press toggles the track for its assigned station pair (e.g., K2 toggles CD). Verify the pre-action state of the track before applying the change. Always add the track if absent, remove if present. Maintain an accurate record of all tracks before and after each action.

#### Critical Check
Before applying any toggle, confirm the current presence/absence of the track for the button's assigned pair (e.g., check if CD exists before pressing K2).

### State Analysis
1. Check pre-action connectivity between inspection_pairs stations (e.g., AB, CD, BE).
2. Classify as direct (track exists), indirect (connected via other stations), or disconnected.
3. Apply button action to toggle the specified track, preserving other connections.

### Track Prioritization
Focus on tracks critical to the goal state (e.g., AB, CD, DE). Avoid redundant changes; verify post-action connectivity using the three classifications.

### Core Strategies
- **Toggle-based adjustment**: Pressing a button toggles the track for its assigned pair (e.g., K1: AB). Verify current state before pressing.
- **Iterative removal**: Prioritize removing non-essential tracks (e.g., K3: BE) to simplify connectivity analysis.
- **Sequential button strategy**: Apply button presses incrementally, focusing on one track at a time to control state changes.
- **Indirect track validation**: Check if button presses enable indirect connections (e.g., K2: CD enabling AC via intermediate tracks).


## Transition rules

### References
- [Track Classification Checklist]([references/Track Classification Checklist.md](references/Track%20Classification%20Checklist.md)): Direct/indirect/disconnected state definitions
- [Transition Patterns](references/transition-patterns.md): Sequential indirect track additions and network topology changes
- [Transition Evidence](references/transition-rule-evidence.md): Button impact analysis and state examples

## File references/Track Classification Checklist.md

- **Direct**: Track exists between stations (e.g., AB).
- **Indirect**: Stations connected via 1+ intermediate tracks (e.g., A-C-D-B for AB).
- **Disconnected**: No path exists between stations.

Use this to validate pre/post-action states and ensure button presses achieve intended connectivity.

## File references/transition-patterns.md

## Sequential Indirect Track Additions
Indirect tracks (e.g., AC) may emerge from sequential button presses even if not directly assigned. This occurs when:
1. Intermediate tracks are added/removed
2. New routes are enabled through existing tracks
3. The network's topology changes mid-sequence

Example: Pressing K2 (CD) after removing BE might enable AC via a newly formed path.

## File references/transition-rule-evidence.md

## Transition Rule Evidence

### Direct/Indirect/Disconnected States
- **Direct**: Track exists between stations (e.g., AB).
- **Indirect**: Connected via 2+ tracks (e.g., A-C-D-B).
- **Disconnected**: No path exists (e.g., A-B and C-D with no bridges).

### Button Impact Analysis
- Buttons toggle their assigned track (e.g., K1: AB). Removals disable tracks if they don't contribute to the goal.
- Always verify pre-action state matches inspection_pairs (e.g., K1: AB).

