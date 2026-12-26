# Track Modification Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1-K3) based on the inspection pair relationship (direct/indirect/disconnected) and rule-based modifications.

## Possible Strategies
1. Analyze current track configuration
2. Classify inspection pair relationship (direct/indirect/disconnected)
3. Apply rule-based edit (add/remove) to target track
4. Generate updated track map while preserving all other tracks

## Retrieved Lessons
- **state-prediction-r03-h02**: K2 (CD) removes BD when CD is indirectly connected (via B). K3 (BE) removes BE when direct. K1 (AB) removes connected tracks when AB is direct.
- **track-modification-abstract-r03**: Direct relationships trigger removal of the inspection pair's track. Indirect relationships trigger removal of tracks from existing indirect paths. Disconnected relationships trigger addition of connecting tracks.
- **button-track-edit-logic-r03**: Button effects depend on pre-press relationship state. Direct → remove inspection pair track. Indirect → remove from existing indirect path. Disconnected → add connecting track.

## Execution Checklist
1. **Identify inspection pair**: For K2, the pair is CD.
2. **Classify relationship**:
   - Direct: CD track exists (present in initial tracks).
   - Indirect: CD connected via other stations (not applicable here).
   - Disconnected: No connection between C and D (not applicable here).
3. **Apply rule**:
   - For K2 when CD is **direct**, remove the CD track (based on pattern from K3 removing BE when direct).
4. **Preserve all other tracks**.

## Cautions
- Rule table dependencies: Specific edits depend on lower-level rules (e.g., K2's behavior when CD is direct is inferred from K3's behavior).
- Potential for multiple valid edits: Some scenarios (e.g., K2 with direct CD) lack explicit evidence but follow inferred patterns.
- Environment-specific relationship classification: Ensure accurate classification of direct/indirect/disconnected states before applying rules.

Current observations and environment feedback always override this skill.