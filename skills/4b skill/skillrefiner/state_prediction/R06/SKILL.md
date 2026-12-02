```markdown
---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Button action logic
For each button press:
1. Identify the inspection_pair (e.g., K1: AB)
2. Check if the track between the pair exists in the current map
3. If track exists, remove it; if it does not, add it
4. Only modify the track directly associated with the inspection_pair; do not alter other tracks

### Connectivity classification
Classify pairs as:
- direct: track exists between stations
- indirect: stations connected via other stations
- disconnected: no route connects stations
```