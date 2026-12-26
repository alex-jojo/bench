---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Targeting & Button Logic
- **Always modify only the track specified by the inspection pair** (e.g., K1 → AB, K2 → CD, K3 → BE). Never alter unrelated tracks.
- **Button toggle behavior**: Pressing a button adds/removes its inspection pair track (e.g., K1 toggles AB). Verify pre-action state before applying changes.

### Pre-Action Verification
1. Confirm the inspection pair's track exists/absents in the current map.
2. Classify relationship: 
   - *Direct*: Track exists (e.g., AB present)
   - *Indirect*: Connected via other tracks (e.g., BE + alternative path)
   - *Disconnected*: No path exists (e.g., CD removed with no alternatives)

### Button-Specific Rules
- **K1 (AB)**: Adds AB if absent; removes AB if present
- **K2 (CD)**: Adds CD if absent; removes CD if present
- **K3 (BE)**: Adds BE if absent; removes BE if present

### Post-Action Assessment
1. Check direct track existence
2. If absent, verify indirect connectivity via other stations
3. Confirm final state (direct/indirect/disconnected) against full track map

### Failure Prevention
- **Goal Track Persistence**: Never remove tracks critical to goal connections. Tracks in the goal state must remain present unless explicitly allowed.
- **Avoid Non-Essential Removals**: Removing unused tracks (e.g., AE) may disrupt routes. Always verify inspection pair's track state before pressing any button.
