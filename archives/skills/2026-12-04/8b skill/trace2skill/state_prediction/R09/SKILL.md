# Complete skill directory

## File SKILL.md

---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button Action Scope
Each button press toggles only its assigned inspection_pair track (e.g., K1 ↔ AB). Verify no other tracks are modified. Confirm track presence/absence before pressing to ensure correct toggle.

### Button Application Rules
1. Verify inspection_pair (e.g., K1 ↔ AB) before modifying tracks.
2. Only modify the exact track between assigned stations (e.g., K3 affects BE, not AD).
3. Add tracks if absent (direct connection), remove if present (indirect/disconnected state).
4. Maintain critical tracks unless explicitly targeted by the action.

### Track Toggle Protocol
- Pre-action check: Confirm target track's state (present/absent).
- Post-action validation: Ensure only the inspection_pair track was modified.
- Document unresolved effects when track states conflict with goal requirements.

### Core Strategies
- **Toggle Rule**: Buttons (e.g., K1/AB) flip their assigned track's presence. Always verify current state before pressing.
- **Simplify First**: Remove non-goal tracks (e.g., CD, AE) to reduce complexity.
- **Sequential Addition**: Add tracks incrementally (e.g., K3 → K2 → K1) while verifying connectivity after each change.
- **State Dependency**: Buttons may affect non-inspection tracks based on context (e.g., K2 might add BD).
- **Prioritize High-Impact Edits**: Use buttons for critical connections (e.g., BE) that directly complete goals.
- **Indirect Planning**: Create routes through intermediate steps (e.g., K1+K3 = A-B-E) while ensuring state validity after each press.

### Button Order Impact
- Press K3 (BE) before K1 (AB) to enable indirect paths. Avoid redundant track creation by checking existing connections.

### Track Maintenance Rule
Preserve all tracks critical to the goal unless explicitly targeted by the button press. Remove only tracks directly specified in inspection_pairs.

- Refer to [transition-rule-evidence](references/transition-rule-evidence.md) for detailed toggle logic enforcement and state validation examples.


## File references/transition-rule-evidence.md

---
title: transition-rule-evidence
---

## Key Evidence for Transition Rules

### Direct Connection Validation
- A direct track exists if the button's assigned pair (e.g., AB for K1) is explicitly present.
- Indirect connections require paths through other stations (e.g., A-C-D-B).

### Track Removal Impact
- Removing a track may disconnect stations or force indirect routes.
- Always check connectivity after removals.

### Toggle Logic Enforcement
1. **Pre-Action Check**: Verify the button's assigned pair (e.g., AB for K1) exists in the current state.
2. **Exclusive Modification**: Only add/remove the exact track between the pair (AB, not BA or AC).
3. **Post-Action Validation**: Confirm the track's presence/absence matches the toggle expectation.

*Example*: Pressing K3 (BE) when BE is absent must add it; when present, must remove it.

### Button Order Matters
- Pressing K3 (BE) first ensures BE is added before using K1 (AB) to connect A-B-E.
- Sequential presses avoid overcomplicating the map with redundant paths.

### State Validation
After every action, cross-check the post-state with the pre-state to ensure only the inspection_pair track was modified. For example, pressing K3 (BE) must only affect BE, not introduce AC or DE.

