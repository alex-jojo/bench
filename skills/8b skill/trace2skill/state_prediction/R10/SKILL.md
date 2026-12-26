---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Enforcement
1. **Exclusive targeting**: Verify the inspection pair (e.g., K3 → BE) is the sole track modified by the button's action. Only toggle the track defined by the inspection pair; do not alter unrelated tracks (e.g., K2 modifies CD only, never BC).
2. **State-dependent toggle**: If the inspection pair's track exists, remove it; if absent, add it. No other tracks may change.

### Pre-Action Verification Checklist
- Confirm track existence: Verify the target track (from inspection_pairs) is present before removal to avoid wasted actions.
- Preserve goal tracks: Never remove tracks essential to the goal state unless their absence is guaranteed not to hinder progress.
- Button-track mapping: The inspection pair defines the exact track toggled by the button. Always associate buttons with their specific pair (e.g., K2 = CD) before editing.

### Button Action Rules
- **K1 (AB)**: Toggles BD track. If AB is *direct*, remove BD; if *indirect*, add BD.
- **K2 (CD)**: Toggles CD track. If CD is *direct*, remove CD; if *indirect*, add CD.
- **K3 (BE)**: If BE is *present*, remove BE; if *absent*, add AC.

### Track Inspection Rules
1. Identify inspection pair stations (e.g., K1 → A and B)
2. Check all tracks connected to these stations, not just the inspection pair itself
3. Toggling affects all such tracks, creating/removing direct/indirect connections
4. Verify how this impacts route existence between all station pairs

### Pre-press Relationship Checks
For inspection pairs, determine if stations are:
- **Direct**: A direct track exists (e.g., AB present)
- **Indirect**: Connected via other stations (e.g., A-E-D-B)
- **Disconnected**: No path exists

Apply actions based on this state:
- Removal actions (e.g., K2) only affect direct tracks
- Addition actions (e.g., K1/K3) only affect disconnected pairs

### State Validation
Always confirm the exact track set after the action. For example, if K3 (BE) is pressed on [AB, BC, BE], BE should be removed, and AC added. Ensure no other tracks change unless explicitly stated in rules.
