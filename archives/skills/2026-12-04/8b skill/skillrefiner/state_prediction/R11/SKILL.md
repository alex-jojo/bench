name: r11-next-state
description: Predict the complete state after one action.

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Direct Track Toggle**: Pressing a button toggles the track between its assigned inspection pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). This directly affects connectivity classifications (direct/indirect/disconnected) for the pair.
2. **Classification Criteria**: A pair is classified as:
   - **direct** if the track exists (regardless of indirect routes)
   - **indirect** if no direct track exists but alternative paths exist
   - **disconnected** only after verifying no alternative paths exist (explicit route verification required)
3. **No Cross-Track Effects**: Button presses ONLY modify their assigned track (e.g., K1 only affects AB), with no unintended modifications to other tracks.

