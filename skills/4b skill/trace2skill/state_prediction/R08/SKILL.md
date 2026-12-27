---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Relationship Determination
1. For inspection pair X-Y, check if a direct track exists
2. If direct track exists: relationship is 'direct'
3. Else, check if stations are connected via other tracks
4. If connected: relationship is 'indirect'
5. Else: relationship is 'disconnected'

### Action Effects
- 'Direct' relationship: Add track between X-Y
- 'Indirect' relationship: Remove track between X-Y
- 'Disconnected' relationship: Add track between X-Y

### Inspection Pair Rules
For each inspection pair, determine the relationship (direct, indirect, disconnected) before the action. Apply the following rules:
- **K1 (AB)**: If direct, remove AB. If indirect, add AB. If disconnected, add AB.
- **K2 (CD)**: If direct, remove CD. If indirect, add CD.
- **K3 (BE)**: If direct, remove BE. If indirect, remove BE. If disconnected, add BE

### Track Modification Rules
- Only modify the track directly associated with the inspection pair
- Verify the track exists in the pre-press state before applying changes
- If the track is absent, add it; if present, remove it based on relationship

### State Tracking
- Record pre-press and post-press track maps
- Compare states to detect unintended modifications
- Track cumulative effects of repeated presses
