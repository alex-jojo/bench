---
name: r05-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Key-Track Verification
1. **Confirm track presence** in `before` state before toggling: existing tracks are removed, absent tracks are added.
2. **Strict inspection pair mapping**: Buttons (e.g., K1→AB) modify **only** their specified track; unrelated tracks (e.g., K3→BE cannot affect CE) remain unchanged.

### Pre-action Validation
1. **Verify button-track mapping**: Cross-check `inspection_pairs` (e.g., K1 → AB) before pressing to ensure correct track targeting.
2. **Confirm track existence**: Verify the inspection pair's track exists in the current state before adding/removing.
3. **Preserve goal tracks**: Never remove tracks explicitly required in the goal until final verification.

### Core Strategies
- **Toggle Behavior**: Buttons invert track presence (add if absent, remove if present). Verify current state before pressing.
- **Goal-Driven Prioritization**: Add tracks critical to the goal first (e.g., AB, BE) using inspection pair buttons (K1-K3). Remove non-essential tracks (e.g., CD, AE) to simplify networks.
- **Iterative Construction**: Add one required track per button press; reapply actions to toggle states for fine-tuning.

### Post-action Verification
- **Toggle completion**: Validate the intended track was modified (e.g., K1 (AB) must remove AB if present).
- **Audit transitions**: Confirm track changes match the button's inspection_pair mapping and maintain valid connectivity. Avoid modifying unrelated tracks (e.g., K2 must affect CD, not CE or AC).

### Checklist
Before pressing a button:
1. Confirm the inspection pair's relationship (direct/indirect/disconnected)
2. Prioritize direct connections over indirect paths
3. Remove unused tracks to simplify the map
4. Toggle critical tracks (e.g., K3 for BE) when essential for connectivity
5. Reapply actions iteratively for precision
