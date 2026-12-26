name: r07-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

```

### Core Rule
When pressing a button, ONLY toggle the track explicitly named in inspection_pairs (e.g., K1 toggles AB, K3 toggles BE). Do not modify other tracks.

### Classification Rule
After toggling, determine relationship as:
1. **direct**: Track between stations exists
2. **indirect**: Stations connected via other tracks
3. **disconnected**: No path exists

### Pre-Action Check
Evaluate pre-press connectivity states for the inspection pair's stations, considering all existing tracks.

```