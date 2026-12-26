---
name: r07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Track Correspondence
Always associate the key with its specific inspection pair. For example:
- K1 (AB) affects AB, not unrelated tracks like CE.
- K2 (CD) affects CD, not AC.
- K3 (BE) affects BE, not other tracks.

### Strict Inspection Pair Enforcement
Each button action must strictly modify only the track in its inspection_pair. For example:
- K1 (AB) → modify AB, not CE
- K2 (CD) → modify CD, not AD
- K3 (BE) → modify BE, not DE

### Step-by-Step Processing
1. Identify the inspection_pair for the key (e.g., K3 → BE)
2. Verify the track exists between the pair's stations
3. If present, remove it; if absent, add it
4. Do not alter tracks unrelated to the inspection_pair
5. After modification, confirm the track directly connects the pair's stations

### Failure Prevention
- K1 (AB) → do not add CE or remove AD
- K3 (BE) → do not modify DE or AC
- Always check the direct track between the pair's stations before editing

### Key-Track Mapping Examples
K1 → AB
K2 → CD
K3 → BE

When pressing a key, only modify the track listed in its inspection_pair. For example:
- Pressing K2 (CD) adds/removes CD, not AC or BE.

### State Analysis
- Always verify current connectivity before pressing buttons. The same button may add/remove tracks based on existing state.
- Check if the requested track exists before modifying.

### Track Modification Strategies
- Use intermediate tracks (e.g., AC) to connect stations when direct tracks are absent.
- Target specific tracks with buttons (e.g., K2 for CD/BE) for precise adjustments.

### Goal-Focused Adjustments
- Prioritize adding/removing tracks that directly contribute to the goal, even if they are not tied to inspection pairs.
- Remove tracks not part of the goal to maintain a clean network.

### Classification Guidance
- **Direct**: Add track if stations are directly connected.
- **Indirect**: Maintain existing tracks for connectivity.
- **Disconnected**: Add track if no path exists between stations.

### Verification Checklist
- Does the track exist in the goal state?
- Is the button action aligned with the required relationship (direct/indirect/disconnected)?
- Are unnecessary tracks being removed as in successful cases?
