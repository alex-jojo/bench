---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

## Key-Track Association
- For key K1 (AB): Modify tracks directly connected to AB (e.g., AB, AC, BC)
- For key K2 (CD): Modify tracks directly connected to CD (e.g., CD, CE, DE)
- For key K3 (BE): Modify tracks directly connected to BE (e.g., BE, BF, EF)

## Validation Checks
- **Track Existence**: Always verify the inspection pair's track exists in the before state before adding/removing it.
- **Action Alignment**: The edit must directly modify the track specified by the inspection pair (e.g., K1 affects AB, not AC or DE).

## Relationship Evaluation
- If direct: add/remove the track between the pair
- If indirect: add a track to create direct connectivity
- If disconnected: add a track to connect the pair

## Consistency
- Same button/relationship must apply identical edits across steps.
- Always target the inspection pair's track for each button press. Preserve required tracks (like AD) unless explicitly removed.

### Button Consistency
The same button always performs the same edit. Verify button actions match recorded behavior.

### Track Management
- **Remove redundant tracks**: Eliminate tracks not present in the goal state (e.g., BE, BD) to simplify the map.
- **Add required tracks**: Include tracks explicitly needed for the goal (e.g., DE, CD) to align with objectives.

### Key Strategies
- **Reuse keys**: A single key can target multiple tracks in sequence based on current state.
- **Action order matters**: Sequence edits to narrow the map step-by-step toward the goal.

### Inspection Pair Evaluation
Evaluate the relationship (direct/indirect/disconnected) of the inspection pair. If indirect, consider removing redundant tracks in indirect paths. Prioritize adding tracks that directly contribute to the goal network.

### State Validation
After each action, verify the map matches the goal state by checking:
1. All required tracks are present
2. No redundant tracks remain
3. Disconnected stations are properly connected

### Goal-Oriented Strategies
1. **Goal-Oriented Track Addition**: Prioritize adding tracks (e.g., AC, DE) that directly bridge disconnected pairs in the goal state.
2. **Button Reuse**: Press the same button multiple times to iteratively add/remove tracks (e.g., K2 for CD).
3. **Relationship Check**: Always evaluate the pre-press relationship (direct/indirect/disconnected) before editing to ensure button effects align with current connectivity.
