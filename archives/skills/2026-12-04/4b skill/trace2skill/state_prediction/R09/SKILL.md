---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Verify Key-Track Mapping**: Confirm the exact track (e.g., CD for K2) before applying actions. Misalignment causes invalid transitions like adding BD instead of CD.
2. **Check Track Existence**: Before removing, ensure the track exists in the current state. Removing non-existent tracks (like BE) creates invalid states.
3. **Action-Specific Effects**: Understand if the action adds/removes tracks based on the current state. For example, K2 (CD) should add CD, not AC.

## Inspection Pair Rules
Each key (K1, K2, K3) toggles the track between its inspection pair's stations: K1→AB, K2→CD, K3→BE. Before modifying, verify the current state of the target track (present/absent) to avoid redundant changes. Do not apply actions to tracks outside these associations.

## Goal Feasibility
Before pressing a key, verify that all required tracks for the goal are part of any inspection pair. If not, the goal is unachievable.

## Proven Strategies
- **Targeted Addition**: Add the track identified by the button's inspection pair if it is missing in the current state.
- **Unnecessary Removal**: Remove tracks not part of the goal configuration to maintain efficiency.
- **Sequential Application**: Apply actions in order to build the desired configuration step-by-step.

## Key Pair Focus
Always prioritize tracks in inspection_pairs (AB, CD, BE) for modifications. Avoid changing unrelated tracks unless they affect connectivity.

## Toggle Behavior
Pressing a key toggles the presence of the track between its assigned pair. If the track exists, it is removed; if it doesn't, it is added.

## Sequential Planning
Plan track additions/removals in sequence to build the goal state. Prioritize adding tracks that connect disconnected components first.
