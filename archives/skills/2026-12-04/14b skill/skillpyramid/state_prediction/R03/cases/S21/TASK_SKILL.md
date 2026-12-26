# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) by toggling the track associated with its inspection pair (AB, CD, or BE) based on the pre-press relationship between the pair's stations.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K1 → AB).
2. Classify the pre-press relationship between the pair's stations (direct, indirect, disconnected).
3. Toggle the track associated with the inspection pair based on the relationship:
   - Direct: Toggle the direct track between the pair (AB).
   - Indirect: Toggle a track connected to one of the pair's stations (e.g., AD, BC, DE).
   - Disconnected: Toggle a track that connects the pair (e.g., AB) or a related track (e.g., AC, AE).

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle a track connected to the inspection pair based on the pre-press relationship between the pair's stations. For direct relationships, toggle the track between the pair itself.
- **state-prediction-r03-h03**: When K1 is pressed and the AB pair has a direct relationship (AB track exists), the toggle action removes the AB track.

## Execution Checklist
1. **Analyze Initial Track Configuration**: Confirm the current tracks are [AB, AC, AD, AE, BD, BE, CE, DE].
2. **Classify Inspection Pair Relationship**: 
   - A and B are directly connected via track AB → **direct** relationship.
3. **Apply Toggle Operation**: 
   - For a direct relationship, toggle the AB track (remove it since it's present).
4. **Generate Updated Track List**: 
   - Remove AB from the track list while keeping all other tracks unchanged.

## Cautions
- Ensure the toggle operation is applied **only** to the inspection pair's track (AB) when the relationship is direct.
- Maintain all other tracks unchanged; do not modify tracks unrelated to the inspection pair.
- Verify the pre-press relationship classification (direct/indirect/disconnected) before applying the toggle.

Current observations and environment feedback always override this skill.