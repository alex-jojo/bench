# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) by analyzing the pre-press relationship (direct/indirect/disconnected) between the inspection pair assigned to the button.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K2 → CD)
2. Classify the pre-press relationship between the pair's stations (C and D)
3. Apply the state-dependent toggle logic: 
   - Direct → Toggle the direct track (CD)
   - Indirect → Toggle a connected track (e.g., BD, CE)
   - Disconnected → Toggle the direct track (CD)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle a track connected to the inspection pair based on the pre-press relationship classification. For direct relationships, the track between the pair is toggled.
- **state-prediction-r03-h03**: K2 (CD) removes CD when the relationship is direct and adds CD when the relationship is disconnected.

## Execution Checklist
1. Confirm the inspection pair for K2 is CD
2. Check current tracks for CD presence (direct relationship)
3. Apply toggle: Remove CD (since it's present and direct)
4. Maintain all other tracks (AB, AC, AD, BD, BE, CE, DE)
5. Classify pre-press relationship as "direct" since CD exists

## Cautions
- Same button may have different effects in different initial states; must verify pre-press relationship before applying toggle
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship
- This skill assumes the toggle logic aligns with the observed patterns in the retrieved skills

Current observations and environment feedback always override this skill.