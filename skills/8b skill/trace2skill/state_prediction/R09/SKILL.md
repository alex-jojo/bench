---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button-Track Validation
1. **Confirm inspection_pair mapping**: Verify the button's assigned track (e.g., K1 → AB) is the only target of the action. Prevent unintended changes by ensuring the action only modifies the inspection pair's track.
2. **Toggle behavior**: Pressing a button adds/removes the track if absent/present. Document all additions/removals step-by-step to detect anomalies (e.g., BC removal without K3 press).

### Track Maintenance
- **Preserve required tracks**: Tracks in the initial state (e.g., AD) must remain unless explicitly targeted by the action.
- **Cross-check effects**: After an action, validate the inspected pair's track (e.g., CD for K2) is the only change, using before/after state comparison.

### Pre-Action Validation
1. **Check Goal Track Achievability**: Confirm all goal tracks can be modified by available buttons. If any track (e.g., AC) is unachievable, the goal is impossible.
2. **Avoid Removing Goal Tracks**: Never remove tracks critical to the goal. Verify removal actions do not eliminate required components.
3. **Track Presence After Each Step**: Monitor goal tracks (e.g., BE) through every action. After each button press, confirm required tracks remain intact.

### Post-Action Audits
1. **Audit track states**: Confirm all goal tracks (e.g., AD) are present unless explicitly removed by the action.
2. **Verify relationship changes**: Classify the inspection pair as direct, indirect, or disconnected before/after the action. Ensure the edit aligns with the intended relationship (e.g., K1 adds AB for direct connection).

### Iterative Strategies
- **Prioritize critical tracks**: Remove redundant tracks (e.g., AE, AD) first to simplify the map. Add essential connections (e.g., AB, DE) after simplification.
- **Test button effects incrementally**: Apply actions sequentially, prioritizing tracks that directly impact the inspection pair's classification (e.g., K3 → BE for direct connections).

### Relationship Verification
Always check if the inspection pair is direct (track exists), indirect (connected via others), or disconnected (no path) before/after edits. This ensures precise state control.

⚠️ **Warning**: Never assume track states; always confirm the current map configuration before applying edits.
