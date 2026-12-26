---
name: state-prediction-r03-h19
description: |
  Skill: Button Press Effects and Pair Classification with Track Toggle Reuse
---

## Skill: Button Press Effects and Pair Classification with Track Toggle Reuse

### Supported Rules
1. **Toggle Mechanism**: Pressing a button toggles the track between the stations in its `inspection_pairs` via the `track-toggle-mechanism` skill. For example:
   - Pressing `K1` (AB) triggers `[reuse skill: track-toggle-mechanism | when: K1 pressed | provides: AB track toggle]`.
   - Pressing `K2` (CD) triggers `[reuse skill: track-toggle-mechanism | when: K2 pressed | provides: CD track toggle]`.
   - Pressing `K3` (BE) triggers `[reuse skill: track-toggle-mechanism | when: K3 pressed | provides: BE track toggle]`.

2. **Classification Logic**:
   - **Direct**: The track between the pair exists (e.g., `BE` in initial state).
   - **Indirect**: The track does not exist, but the stations are connected via other tracks (e.g., `BE` absent but connected via `BD` and `DE` in step3).
   - **Disconnected**: No route exists between the pair (e.g., `BE` absent and no alternate paths in step2).

### Applicability
- **Toggled Tracks**: The button's effect is deterministic and depends solely on the current state of the track in `inspection_pairs`, managed by `track-toggle-mechanism`.
- **Route Analysis**: Classification requires evaluating the presence of the direct track and alternative paths (e.g., `BD` and `DE` for `BE` in step3).

### Unresolved Cases
- **Ambiguous Routes**: If the track is absent but alternative paths are unclear (e.g., missing intermediate tracks), the classification may vary. For example, if `DE` were absent in step3, `BE` would be disconnected.
- **Multiple Buttons**: Interactions between button presses (e.g., `K1` and `K2`) could create complex dependencies not captured in this rule set.

### Evidence from Trajectory H19
- **Step1 (K3)**: `BE` exists → **Direct**.
- **Step2 (K3)**: `BE` absent, no alternate paths → **Disconnected**.
- **Step3 (K3)**: `BE` absent, but `BD` and `DE` exist → **Indirect**.
- **Step4 (K1)**: `AB` exists → **Direct**.
- **Step5 (K2)**: `CD` exists → **Direct**.

### Workflow
1. Detect the button press (K1, K2, or K3) and invoke the corresponding track toggle via `track-toggle-mechanism`.
2. Evaluate the current track state and alternative paths to classify the pair as direct, indirect, or disconnected.
3. Record the classification result and update the map state for subsequent steps.

### Verification
- Confirm the track's presence/absence has flipped after the button press via `track-toggle-mechanism`.
- Validate the classification matches the expected state based on track connectivity.

### Constraints / Guardrails
- Only the track assigned to the pressed button is modified via `track-toggle-mechanism`.
- The toggle is deterministic: presence → absence, absence → presence.
- Classification depends on external logic evaluating the updated map state.

### Output
- The classification of the pair (direct/indirect/disconnected) based on the updated track state.
