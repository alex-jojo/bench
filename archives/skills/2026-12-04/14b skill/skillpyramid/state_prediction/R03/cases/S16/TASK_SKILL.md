# Button Toggle Based on Station Relationship

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track modification resulting from a button press (K1, K2, K3) based on the pre-press relationship (direct/indirect/disconnected) between the inspection pair's stations.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K1 → AB, K2 → CD, K3 → BE).
2. Determine the pre-press relationship classification between the pair's stations.
3. Toggle the inspection pair's direct track if it exists (removing it), or add it if absent, based on the relationship classification.

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggling tracks based on pre-press relationship (direct → toggle direct track, indirect → toggle connected track, disconnected → toggle connecting track).
- **state-prediction-r03-h03**: K1 removes BE when A-B are indirect, adds AC when disconnected.
- **state-prediction-r03-h19**: K1 toggles AB (direct), AD/AC (indirect), or a connecting track (disconnected).

## Execution Checklist
1. **Classify pre-press relationship**:
   - **Direct**: AB is present → relationship is "direct".
   - **Indirect**: AB absent but connected via other stations (e.g., A-D-B, A-E-B).
   - **Disconnected**: No path between A and B.
2. **Toggle the inspection pair's track**:
   - **Direct**: Remove AB (present in current tracks).
   - **Indirect**: Toggle a connected track (e.g., AD, AE, BD, BE).
   - **Disconnected**: Add AB or a connecting track (e.g., AC, AE).
3. **Maintain all other tracks unchanged**.

## Cautions
- The same button may have different effects in different states (e.g., K1 removes AB when direct, but adds AC when disconnected).
- Ensure only the inspection pair's track is modified; all other tracks remain unchanged.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.

Current observations and environment feedback always override this skill.