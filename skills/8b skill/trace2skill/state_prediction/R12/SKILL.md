# Complete skill directory

## File SKILL.md

---
name: r12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Verification
1. Confirm the button's inspection_pair mapping (e.g., K1 → AB) before any action.
2. Toggle only the track in its inspection_pair (e.g., K1 affects AB, K3 affects BE). Ignore other tracks.
3. Verify the toggle affects only the specified pair (e.g., K3 (BE) must only modify BE, not AD).

### Action Specificity
- **Only modify the track explicitly assigned to the button** (e.g., K1 affects AB, K2 affects CD). Unrelated tracks (like AE or BD) are invalid.
- **Align with goal**: Added tracks must be explicitly required by the target configuration. Intermediate tracks (e.g., CD in the example) that don't contribute to the goal are invalid.

### Goal Track Verification
1. **Check goal inclusion**: Before using a button, verify if its track is required in the goal. Do not add tracks not in the goal (e.g., AB in H04).
2. **Avoid removing goal tracks**: Never press buttons that remove tracks explicitly listed in the goal (e.g., CD in H04).

### Inspection Pair Toggling
Always check if the button's assigned pair (e.g., K1=AB) exists in the pre-action state. Toggling adds/removes the track between those stations. Prioritize buttons that create direct connections for goal alignment.

### Track Evaluation
1. **Check necessity**: Remove tracks (e.g., CD from K2) not in the goal configuration to simplify connectivity.
2. **Prioritize direct routes**: Add direct tracks (e.g., AD, BD) between goal stations.
3. **Button strategy**: Use buttons (K1-K3) to toggle specific pairs, verifying each action aligns with the goal state.

### Validation
- **Connectivity classification**: Before pressing, classify pairs as direct (track exists), indirect (path exists), or disconnected (no route).
- **Post-action check**: Confirm track existence/absence matches inspection_pairs and validate all goal station connections.
- **Monitor side effects**: Verify unintended consequences, as button presses may affect indirect routes or disconnect stations.

For examples, see [references/transition-rule-evidence.md](references/transition-rule-evidence.md). Network simplification patterns are detailed in [references/network-simplification.md](references/network-simplification.md).


## File references/network-simplification.md

## Network Simplification Patterns
1. Remove tracks not in any minimal spanning tree.
2. Eliminate redundant connections that create cycles without improving connectivity.
3. Prefer indirect routes when direct tracks would complicate the network.

## File references/transition-rule-evidence.md

## Transition Rule Examples
### Correct Behavior
- Pressing K1 (AB) toggles AB track only.
- Pressing K3 (BE) toggles BE track only (e.g., adds BE if absent, removes if present).
### Incorrect Behavior
- Adding AE when K1 is pressed (violates inspection_pair AB).
- Adding AD when K3 is pressed (violates inspection_pair BE).

**Always verify**: The button's inspection_pair defines the **only** track modified during the press.

