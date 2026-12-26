# Complete skill directory

## File SKILL.md

---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Enforcement
- **Strict Pair Compliance**: Each button (K1=AB, K2=CD, K3=BE) ONLY modifies its assigned track. No other tracks may be altered.
- **Toggle Logic**: Inspect pre-action state; add/remove the track if absent/present. All other tracks remain unchanged.

### Verification Protocol
- **Track Presence Check**: Confirm track existence before toggling (e.g., CD absent → add; CD present → remove)
- **Connectivity Impact**: Assess route validity post-change (direct/indirect/disconnected)
- **Goal Verification**: Final state must include all required tracks (e.g., AC)

### Key Strategies
- **Inspection Pair First**: Use K1/K2/K3 to toggle tracks aligned with the goal state; remove redundant paths.
- **Iterative Adjustments**: Modify one track at a time, validating connectivity after each action.
- **Direct Connections**: Prioritize direct tracks (e.g., K3 for BE) over indirect routes.
- **Button Predictability**: Apply the same button consistently (e.g., K2 toggles CD) and verify its network effect.

### Workflow
1. Check pre-action connectivity of inspection_pairs
2. Apply button's effect (toggle track)
3. Classify connection type (direct/indirect/disconnected)
4. Verify all other tracks remain unchanged


## Workflow Guide

Use inspection_pairs to determine modified tracks. Always check pre-action connectivity. Success depends on precise state tracking and classification.

- [Reference](references/transition-rule-evidence.md) for concrete transition examples
- [Patterns](references/button-patterns.md) for button usage examples

## File references/button-patterns.md

---
# Button Pattern Examples

## Consistent Edits
- K1 always adds/removes AB
- K2 always adds/removes CD
- K3 always adds/removes BE

## Verification Steps
1. Check if the button's edit creates direct/indirect connections
2. Confirm the edit doesn't reintroduce disconnected components
3. Prioritize edits that simplify pathfinding

## File references/transition-rule-evidence.md

---
# Transition Rule Evidence
### Direct Connection
- Track AB exists
- Button K1 pressed
- Result: Direct route between A and B

### Indirect Connection
- Tracks AC and CB exist
- Button K3 pressed
- Result: Indirect route between A and B via C

### Disconnected
- No tracks exist
- Button K2 pressed
- Result: No route between C and D

