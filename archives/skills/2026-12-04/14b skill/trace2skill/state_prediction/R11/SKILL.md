---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Button-Track Mapping Rules
- Each button press **must only affect the track defined in inspection_pairs** (e.g., K1=AB, K2=CD, K3=BE). No exceptions.
- The **current state's track composition must not influence** which track is modified. Even if a track in the pair is absent, the action still applies to that pair.
- When toggling, **only the exact track in the inspection pair** is added/removed. For example, pressing K3 must modify BE, not any other track.

### Connection Status Rules
1. **Direct**: If the inspection pair has a direct track, the button press removes it.
2. **Indirect**: If connected via other stations, the button adds a track that completes the route (e.g., adding BE when A-B is connected via E-D).
3. **Disconnected**: If no route exists, the button adds a direct track between the pair (e.g., K2 added CD when disconnected).
Always verify the pre-action relationship between the inspection pair using the `inspection_pairs` mapping before applying edits.

### Toggle Logic and Verification
1. **Identify the inspection pair** for the pressed button (e.g., K3 → BE)
2. **Check presence** in the `before` state:
   - If present: remove it in the `after` state
   - If absent: add it in the `after` state
3. **Leave all other tracks unchanged**
4. **Validation checkpoints**:
   - Verify the button's assigned track pair matches inspection_pairs exactly
   - Confirm no other tracks are modified besides the assigned pair
   - Ensure toggle logic aligns with the track's pre-action state

### Track Modification Strategies
- **Strategic Removal**: Prioritize eliminating tracks not present in the goal state (e.g., AD, CE) to simplify the map. Removing non-inspection-pair tracks (e.g., K2 removing AD) can enable future additions.
- **Indirect Track Addition**: Pressing a button may add a track connected to either station in the inspection pair (e.g., K2 (CD) adding DE connected to D). Always check for such indirect additions.
- **Goal-Aligned Modifications**: When adding tracks, prioritize those present in the target state. Use relevant buttons to add goal-specific tracks directly.
- **Iterative Refinement**: Alternate between removal and addition steps to gradually build the goal state. Avoid overcomplicating the map by ensuring each action directly contributes to the target configuration.

### Proven Strategies
- **Track Removal for Goal Alignment**: Remove tracks not present in the goal state early to simplify the map.
- **Iterative Track Addition**: Add required tracks incrementally, one at a time, to maintain control over the transition process.
- **Prioritize Goal Tracks**: Add tracks present in the goal state before removing any tracks. Focus on introducing required connections (e.g., CD, BE, AC) first.
- **Unrelated Button Utilization**: Press buttons not directly assigned to the goal pair (e.g., K2 for BE goal) to add tracks to goal stations (e.g., DE via K2 for BE pair).
- **Iterative Replacement Workflow**: Use multiple button presses to systematically replace tracks, leveraging the toggle behavior to remove one track and enable another in sequence.
