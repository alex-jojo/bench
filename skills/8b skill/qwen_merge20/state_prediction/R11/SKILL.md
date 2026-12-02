

# Track Connectivity Classification Skill

## Application Procedure
1. **Identify Button**: Determine which button (K1, K2, K3) is pressed using `inspection_pairs`.
2. **Check Track State**: Verify if the track between the button's assigned pair (AB, CD, BE) exists in the current map.
3. **Classify Relationship**:
   - **Direct**: Track exists (e.g., AB, CD, BE).
   - **Indirect**: Track is absent but stations are connected via other tracks (e.g., B-E via C).
   - **Disconnected**: Track is absent and no indirect path exists.
4. **Update Map**: Toggle the track (add/remove) as per the button press.

## Conditional Rules
- **Direct Connection**:
  - If the track between the button's assigned pair exists in the map before the press, classify as **direct**.
  - Example: Pressing K3 (BE) when BE is present → **direct**.
- **Indirect Connection**:
  - If the track is absent but stations are connected through other tracks (e.g., B-E via C), classify as **indirect**.
  - Example: Pressing K3 (BE) when BE is absent but B-C-E exists → **indirect**.
- **Disconnected**:
  - If the track is absent and no indirect path exists, classify as **disconnected**.
  - Example: Pressing K2 (CD) when CD is absent and C/D are isolated → **disconnected**.

## Button Toggle Behavior
- **K1 (AB)**: Toggles AB track.
- **K2 (CD)**: Toggles CD track.
- **K3 (BE)**: Toggles BE track.
- **Effect**: Always adds/removes the track specified in `inspection_pairs`. No other tracks are modified.

## Unresolved Cases
1. **Data Inconsistencies**:
   - Some steps in trajectories show unintended track changes (e.g., AE or CE being modified when pressing K3). These may stem from recording errors or unobserved side effects.
   - Example: Step 1 of trajectory H05 shows BE being removed despite not being present, conflicting with toggle logic.
2. **Indirect Path Ambiguity**:
   - If multiple paths exist (e.g., AB and AE both present), the classification remains **direct** as long as the track exists.
   - Example: Pressing K1 (AB) when AB is absent but AE is present → **indirect** (since AB is absent, but A-E exists).
3. **Dynamic State Changes**:
   - The same button press may yield different classifications in different states (e.g., K1 toggles AB, altering classifications between steps).

## Notes
- **Prioritization**: Direct connections override indirect paths in classification.
- **Terminal Reward**: A failed submission (0) does not invalidate toggle behavior but indicates the goal state was not achieved within the action budget.
- **Edge Cases**: Untested scenarios (e.g., indirect effects of button presses on unrelated tracks) remain unresolved.

This skill assumes deterministic toggle behavior for buttons and prioritizes direct track presence for classification. Data inconsistencies and unobserved side effects are noted but do not invalidate the core rules.