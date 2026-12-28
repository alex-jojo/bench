# Predict Track Map for K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, focusing on the pre-press relationship of the inspection pair AB and applying the corresponding track edit.

## Possible Strategies
1. Analyze the pre-press relationship of AB (direct/indirect/disconnected) based on the current track map.
2. Apply the rule for K1: if the relationship is direct, remove the track AB; if indirect, add a track to connect AB; if disconnected, add a track to connect AB.
3. Update the track map state with the applied edit.

## Retrieved Lessons
- **state-prediction-r12-h10**: K1 (AB) removes AB when the relationship is direct.
- **state-prediction-r12-h06**: K1 (AB) removes AB when direct, and the edit is consistent across states.
- **state-prediction-r12-h16**: Pre-press relationships determine the edit logic for K1.

## Execution Checklist
1. **Check pre-press relationship of AB**:  
   - Current tracks include AB (direct relationship).  
2. **Apply K1 edit**:  
   - Since AB is direct, remove the track AB.  
3. **Update track map**:  
   - Remove AB from the current track list.  
4. **Verify result**:  
   - Confirm the final track map excludes AB and includes all other tracks.

## Cautions
- The same button (K1) and relationship (direct) always select the same edit (remove AB).  
- Effects may vary if the track map state changes between presses.  
- Ensure no other tracks are modified unless explicitly required by the relationship.  

Current observations and environment feedback always override this skill.