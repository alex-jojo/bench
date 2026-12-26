# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map changes after pressing a button (K1, K2, K3) that toggles the inspection pair's track based on its pre-press relationship state.

## Possible Strategies
1. Identify the inspection pair from `inspection_pairs` based on the button pressed.
2. Classify the pre-press relationship (direct/indirect/disconnected) for the pair.
3. Toggle the track's presence (add/remove) based on the relationship:
   - **Direct**: Remove the track.
   - **Indirect/Disconnected**: Add the track.
4. For K2 (CD), delegate to a shared CD toggle logic based on relationship state.
5. For K1/K3, note potential inconsistencies where the action may affect unrelated tracks (e.g., K3 adding BD instead of BE).

## Retrieved Lessons
- **state-prediction-r12-h03**: K3 adds BD track when BE is disconnected. However, this may not align with the inspection pair BE.
- **state-prediction-r12-h07**: K3 adds BD when BE is disconnected and removes BD when BE is indirectly connected. This suggests K3's effect may not directly target BE.
- **state-prediction-r12-h02**: K3's behavior is inconsistent, adding different tracks (AD, BD) depending on the state, which contradicts the problem's assertion of consistent edits per button/relationship.

## Execution Checklist
1. **Map Button to Inspection Pair**:
   - K1: AB
   - K2: CD
   - K3: BE

2. **Classify Pre-Press Relationship**:
   - Check if the inspection pair has a direct track.
   - If no direct track, check if connected via other stations (indirect).
   - If no connection exists (disconnected).

3. **Toggle Track Based on Relationship**:
   - **For K2 (CD)**: Use shared CD toggle logic. If CD is direct, remove it; if indirect/disconnected, add it.
   - **For K1/K3**: 
     - If relationship is direct, remove the inspection pair's track.
     - If indirect/disconnected, add the inspection pair's track.
     - **Note**: Observed inconsistencies (e.g., K3 adding BD instead of BE) may require further validation.

4. **Update Track Map**:
   - Add/remove the relevant track(s) based on the above logic.
   - Ensure all other tracks remain unchanged.

5. **Verify No Unintended Modifications**:
   - Confirm only the targeted track(s) are modified.
   - Ensure no new tracks are added unless explicitly dictated by the button's logic.

## Cautions
- **K1/K3 Inconsistencies**: These buttons may affect tracks unrelated to their inspection pairs (e.g., K3 adding BD instead of BE). This contradicts the problem's rule that the same button and relationship always select the same edit.
- **K2 Dependency**: K2's behavior is strictly governed by the CD toggle logic and relationship state. Ensure accurate classification of the CD relationship before toggling.
- **Environment Feedback**: Always override this skill with current observations. For example, if K3 adds BD instead of BE, adjust predictions accordingly.

Current observations and environment feedback always override this skill.