---
name: r12-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button edit rules
- **K1 toggles AB**: When AB is disconnected, pressing K1 adds AB. When AB is direct, pressing K1 removes AB. When AB is indirect, pressing K1 adds AB (conflict in R12/H10, unresolved).
- **K2 toggles CD**: When CD is disconnected, pressing K2 adds CD. When CD is direct, pressing K2 removes CD. When CD is indirect, pressing K2 adds CD (conflict in R12/H02, unresolved).
- **K3 toggles BE**: When BE is disconnected, pressing K3 adds BE. When BE is direct, pressing K3 removes BE. When BE is indirect, pressing K3 adds BE (conflict in R12/H15, unresolved).

## Relationship classification
- **Direct**: Inspection pair has a direct track (e.g., AB exists). 
- **Indirect**: Inspection pair is connected via other stations (e.g., A-E-B). 
- **Disconnected**: No track or path exists between inspection pair stations.

## State update logic
1. **Identify the inspection pair** (AB, CD, BE) based on the pressed button. 
2. **Classify the pre-press relationship** of the inspection pair: 
   - Direct: Track exists directly between stations. 
   - Indirect: Path exists via other stations. 
   - Disconnected: No track or path exists. 
3. **Apply the toggle** to the inspection pair's track: 
   - Add if disconnected or indirect. 
   - Remove if direct. 
4. **Preserve all other tracks** unchanged. 

## Key observations
- Conflicts in R12/H10 (K1 adds AE instead of AB) and R12/H15 (K3 removes BE but it remains) are unresolved. 
- Pre-press relationship determines the exact track modification, not the inspection pair's directness. 
- Button edits depend on the current map state, not static rules. 

