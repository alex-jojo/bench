---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

### K1 (AB)
- If the pre-press relationship is **disconnected**, add AB.
- If the pre-press relationship is **direct**, remove AB.

### K2 (CD)
- If the pre-press relationship is **direct**, remove CD.
- If the pre-press relationship is **disconnected**, add CD.

### K3 (BE)
- If the pre-press relationship is **disconnected**, add BE.
- If the pre-press relationship is **direct**, remove BE.

### Relationship classification
- **Direct**: Track exists between the stations.
- **Indirect**: No direct track, but stations are connected via other stations.
- **Disconnected**: No route connects the stations.

### Notes
- The edit always targets the inspection pair's track (AB, CD, or BE) based on its pre-press relationship.
- Conflicting cases (e.g., R10/H03, R10/H12) suggest potential side effects, but the primary action is determined by the inspection pair's relationship.

## Key Observations
- R10/H03: Pressing K3 (BE) removes AD when BE is disconnected, indicating possible side effects.
- R10/H12: Pressing K3 (BE) when disconnected does not add BE, contradicting expected behavior.
- R10/H14: Pressing K2 (CD) when disconnected removes CD, aligning with the rule but conflicting with other cases.

confidence:0.8