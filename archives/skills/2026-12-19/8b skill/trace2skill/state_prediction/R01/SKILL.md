---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Association
Actions must target the track defined by the inspection_pair for the pressed button. For example:
- K1 modifies AB
- K2 modifies CD
- K3 modifies BE

### Pre-Press Relationship Check
Before applying any edit, determine the pre-press relationship (direct/indirect/disconnected) of the inspection pair. This relationship dictates whether the edit adds or removes the track: 
- **Direct**: Add the track if absent, remove if present
- **Indirect**: Remove the track if absent (to simplify)
- **Disconnected**: Add the track to establish connectivity
Always verify the current state of the inspection pair's track (e.g., AB for K1) before applying the button press.

### Button Action Rules
1. **Toggle Inspection Pair Track**: Pressing a button flips the presence of its inspection pair track (e.g., K1 toggles AB). Always target the exact track defined in inspection_pairs.
2. **Indirect Track Addition**: If the goal requires a track not in the inspection pair, the button may add it as a secondary effect (e.g., K2 adds BC/AD). Verify if the inspection pair’s toggle creates a needed route.
3. **Remove Redundant Tracks**: Eliminate tracks not in the goal state (e.g., AB/BE/DE) to simplify the map and ensure final alignment with the goal.

### Key Strategies
- **Prioritize inspection pair tracks**: Toggle tracks directly related to the inspection pair first to minimize unintended complexity.
- **Sequence actions incrementally**: Remove superfluous tracks before adding critical ones to address dependencies stepwise.
- **Leverage button consistency**: Use the same button for repeated edits on its assigned track to ensure predictable state transitions.
- **Iterative refinement**: Systematically eliminate non-essential tracks through incremental changes, adding tracks only when necessary to approach the goal state.
- **Dynamic track addition**: Use inspection pairs to add tracks that indirectly connect stations, adapting to evolving network states.
- **Prioritize indirect connections**: Create alternative routes when direct tracks cannot be added, ensuring goal completion through connectivity.

### Best Practices
- **Prioritize removal**: Eliminate non-essential tracks (e.g., AC, DE) before adding new ones to minimize interference.
- **Indirect connections**: Use buttons to add tracks that enable indirect routes (e.g., K1 for AE, K2 for BC/AD).
- **Sequential targeting**: Address one missing track at a time (e.g., AE → BC → AD) to maintain map simplicity and goal progress.

### Common Pitfalls
- Avoid adding/removing tracks unrelated to the inspection pair.
- Do not assume indirect connections exist unless explicitly verified.
