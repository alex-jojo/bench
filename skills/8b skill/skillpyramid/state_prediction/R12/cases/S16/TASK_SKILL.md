# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after a single button press by applying inspection pair rules and tracking relationships between stations.

## Possible Strategies
1. Identify the inspection pair for the button (K1 → AB)
2. Classify the pre-press relationship between the stations (direct/indirect/disconnected)
3. Apply the toggle operation to the target track based on the relationship
4. Predict the resulting track configuration

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (state-prediction-r12-h03)
- **Direct relationship** means the track exists between the stations (state-prediction-r12-h02)
- **Toggle operation** adds/removes the target track (state-prediction-r12-h12)

## Execution Checklist
- **Pre-press relationship classification:** 
  - Check if AB track exists in current tracks
  - Since AB is present, relationship is **direct**
- **Apply toggle operation:** 
  - Remove AB track (since it's present)
- **Resulting track map:** 
  - All current tracks except AB: AD, AE, BC, BD, BE, CE

## Cautions
- Ensure only the inspection pair's target track is modified
- Verify that the toggle operation follows the established pattern
- The same action may have different effects based on current state

Current observations and environment feedback always override this skill.