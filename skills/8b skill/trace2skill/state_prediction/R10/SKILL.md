# Complete skill directory

## File SKILL.md

---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Specificity
Each button press exclusively toggles the track defined in inspection_pairs (e.g., K1 = AB). Verify the button's assigned track before pressing; only modify the pair listed in `inspection_pairs`.

### Track Toggling Rules
- Buttons invert the presence of their assigned track: add if absent, remove if present.
- All other tracks must remain unchanged unless explicitly removed by the action.
- Always confirm pre-action track presence to ensure correct toggling.

### Critical Validation
1. **Inspection Pair Enforcement**: Only modify tracks explicitly listed in `inspection_pairs` (e.g., K3 = BE). Example: K2 (CD) affects only CD, not BC.
2. **Goal Track Preservation**: Avoid removing tracks critical to the goal (e.g., BE) unless required. Verify if removal would disconnect required stations.
3. **State Verification**: After each action, cross-check the map to ensure only the inspected track changed. Confirm the final state matches the goal exactly.

### Connectivity Classification
- **Direct**: Track exists between stations (e.g., AB). Even if other routes exist, this is a direct connection.
- **Indirect**: Stations connected via other stations (e.g., A-B-E for AE).
- **Disconnected**: No path exists between stations (e.g., C and D if CD is absent and no other paths exist).

### Iterative Refinement
Use buttons to add/remove tracks incrementally. Prioritize goal tracks first, then remove non-goal tracks. Reuse buttons to refine the network step-by-step.


## References

- [Button Assignment Logic](references/button-assignment.md): Detailed examples of track-button mappings and state transitions.
- [Indirect Connectivity](references/indirect-routes.md): Strategies for evaluating indirect paths and their implications.
- [Transition Rule Evidence](references/transition-rule-evidence.md): Detailed connectivity assessment and button action logic.

## File references/button-assignment.md

## Button Assignment Examples
- **K1 (AB)**: Adding AB creates a direct link; removing it breaks A-B connectivity.
- **K2 (CD)**: Ensure CD's presence/absence aligns with your goal before pressing.
- **K3 (BE)**: Monitor BE's state to avoid disconnecting B-E routes.

## File references/indirect-routes.md

## Indirect Route Evaluation
1. Check if direct track exists via inspection_pairs.
2. If absent, assess if existing tracks form an indirect path (e.g., A-E-B for A-B).
3. Prioritize routes that maintain connectivity between all stations in the goal.

## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed analysis of track toggle behavior, state validation, and connectivity classification

## Toggle Logic
Buttons always invert their track's presence. For example, K3 (BE) adds BE if absent, removes it if present.

## Validation Checks
Intermediate states must match the goal. Extra tracks accumulate when validation is skipped, leading to failed attempts.

## Connectivity Assessment
- **Direct**: A track exists between stations (e.g., AB).
- **Indirect**: Stations connected via other stations (e.g., A-B-E for AE).
- **Disconnected**: No path exists between stations (e.g., C and D if CD is absent and no other paths exist).

## Button Action Logic
When pressing a button:
1. Check if the track exists (based on inspection_pairs)
2. Toggle its presence
3. Verify how this affects connectivity between all station pairs
4. Document any unresolved effects (e.g., partial connections)
---

