---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Enforcement
1. **Target Track Rule**: Buttons only modify tracks defined by their inspection pair (e.g., K1 modifies AB, K2 modifies CD, K3 modifies BE). Never target unrelated tracks.
2. **Deterministic Effect**: Pressing a button always toggles its inspection pair track, regardless of current state. If AB exists, pressing K1 removes it; if AB doesn't exist, pressing K1 adds it.
3. **Verification Steps**: Cross-reference inspection_pair mapping before edits (e.g., K1→AB). After actions, validate only the inspection pair's designated track was modified (e.g., K3 affects only BE).

### Button-Track Mapping Verification
Always cross-check inspection_pairs (e.g., K3 → BE) before actions. Edits must exclusively target the track specified in the mapping, not related tracks (e.g., K1 only affects AB, not AC). Document this relationship explicitly.

### Track State Verification
1. **Pre-action**: Confirm the inspection pair's track exists/absents before toggling.
2. **Post-action**: Validate the track's presence (for additions) or absence (for removals) to prevent unintended state changes.

### Button Press Specificity
Actions must modify **only** the track between the inspection pair's stations (e.g., K2=CD affects CD, not CE). Failures here indicate misaligned target tracking.

### Goal Track Validation
After each action: 
1. Ensure goal tracks (from inspection_pairs) are retained
2. Remove non-goal tracks as needed
3. Verify no unintended tracks (like DE) are added. Document intermediate states to track progress.

### Dynamic Button Effects
The same button may add/remove different tracks based on current state (e.g., K3 might remove AD or add DE). Never assume fixed operations; always check existing connections.

### Incremental Adjustments
1. Prioritize critical connections (e.g., CD, DE) first
2. Add/remove tracks step-by-step while verifying each change's impact
3. Avoid removing tracks essential for direct connections

### Redundancy Management
- Remove non-inspection-pair tracks (e.g., BE, BC) first to simplify network
- Always confirm a track's necessity before deletion
- Use pre-press relationship analysis to predict connectivity impacts

⚠️ **Critical Verification**: Never act on an inspection pair without confirming its current state. Buttons may toggle existing tracks or create new ones based on context.
