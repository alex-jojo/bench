# Track State Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a single button press (K1, K2, or K3) by analyzing the pre-press relationship (direct/indirect/disconnected) between the inspection pair and applying state-dependent toggle logic.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K2 → CD).
2. Determine the pre-press relationship between the pair's stations (C and D).
3. Apply the toggle operation (add/remove track) based on the relationship:
   - Direct: Remove the direct track (CD).
   - Indirect: Toggle a connected track (e.g., BD, AD).
   - Disconnected: Add the direct track (CD).
4. Update the track map and verify the new relationship classification.

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle a track connected to the inspection pair based on the pre-press relationship. For K2 (CD), if direct, remove CD.
- **state-prediction-r03-h03**: K2 (CD) removes BD when disconnected but adds CD when disconnected in different states, showing context-dependent behavior.

## Execution Checklist
1. **Pre-Press Relationship Check**:
   - Current tracks include CD → C and D are directly connected (classification: direct).
2. **Apply Toggle**:
   - Since the relationship is direct, remove the CD track (as per K2's behavior in state-prediction-r03-h03).
3. **Update Track Map**:
   - Remove CD from the current tracks: [AB, AC, AD, BD, BE, DE].
4. **Post-Press Relationship**:
   - C and D are now connected via A (AC and AD) → classification becomes indirect.

## Cautions
- The same button (K2) may have different effects depending on the pre-press state (e.g., removing BD when disconnected vs. removing CD when direct).
- Always verify the new relationship classification after the toggle, as indirect connectivity may exist through other stations.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.

Current observations and environment feedback always override this skill.