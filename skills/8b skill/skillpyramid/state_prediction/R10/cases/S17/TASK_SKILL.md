# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map after pressing a button by analyzing the pre-press relationship of the inspection pair and applying the button's toggle effect.

## Possible Strategies
1. Classify the pre-press relationship of the inspection pair (AB) using track presence checks.
2. Apply the button's (K1) toggle effect based on the classification.
3. Update the track map state by adding/removing the target track.

## Retrieved Lessons
- **state-prediction-r10-h02**: K1 toggles AE, not the inspection pair track. This suggests the button's edit targets a specific track (AE) regardless of the inspection pair.
- **track-toggle-r10-h04**: Pre-press relationship determines toggle target. If the inspection pair (AB) is direct (track present), the button's effect (removing AE) is applied.
- **track-toggle-via-inspection-pairs**: Assumes inspection pairs are AB, CD, or BE, and toggles tracks based on their presence.

## Execution Checklist
1. **Verify Initial State**: Confirm current tracks include AB, AC, AD, AE, BC, BD, BE, CE.
2. **Classify Relationship**: 
   - AB is present → **Direct** relationship.
3. **Apply Button Effect**: 
   - K1 toggles AE (per state-prediction-r10-h02). Since AE is present, it will be removed.
4. **Update Track Map**: 
   - Remove AE from the track list.
5. **Final Map**: 
   - Tracks after pressing K1: AB, AC, AD, BC, BD, BE, CE.

## Cautions
- Assumes K1's effect is consistently toggling AE, not the inspection pair track (AB).
- Relies on the initial state verification; if tracks differ, reclassify relationships.
- Does not account for indirect connections or dynamic state changes beyond single button press.

Current observations and environment feedback always override this skill.