---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Pre-press verification
1. Check if the inspection pair's track exists in the before state
2. Classify relationship as direct/indirect/disconnected based on pre-action connectivity
3. For direct/indirect goals: Ensure exact track (e.g., AB) is explicitly present; indirect routes are insufficient
4. Audit goal tracks: All required tracks (e.g., AC) must be explicitly present in the state

### Inspection Pair Targeting
- The inspection pair defines the relationship but does not restrict the edit's target track
- Same button/relationship always selects same edit
- Edits may affect any track, but must respect inspection pair's defined relationship

### Button-specific transition rules
- **K1 (AB)**: Toggles AB track (adds if absent, removes if present); may also toggle CE track based on state
- **K2 (CD)**: Toggles CD track; adds AC *only when CD exists*; adds DE *if BD and CE are present*; adds AC *if CD, BD, CE, and DE exist*
- **K3 (BE)**: Toggles BE track; removes AD *when AD is present* and BD/CE are present

### Toggle Behavior
- Pressing a button toggles its assigned track's presence (adds if absent, removes if present)
- Always check pre-action state for inspection pair's track before editing
- If track exists, removal may break goal progress; ensure alignment with goal state

### State Preservation
- Do not remove tracks critical to the goal state unless explicitly targeted
- If track is present in initial state and not specified in action, it must remain unchanged
- Record intermediate states after each modification; revert action if track change does not match inspection pair's track
