# Track Map Prediction for K2 (CD)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K2 by analyzing the pre-press connectivity of inspection pair CD and applying the button's track edit.

## Possible Strategies
1. Determine the pre-press relationship between stations C and D using track-presence-connectivity-check
2. Identify K2's track edit (add/remove CD) based on inspection pair rules
3. Apply the edit to the current track configuration

## Retrieved Lessons
- K2 toggles the CD track (state-prediction-r06-h20)
- Pre-press relationship classification uses track-presence-connectivity-check (state-prediction-r06-h13)
- Indirect connections exist through AC/AD/BD/DE (state-prediction-r06-h07)

## Execution Checklist
1. **Check Current Tracks**: Confirm presence of AC, AD, AE, BC, BD, CE, DE (no CD)
2. **Classify Relationship**: 
   - No direct CD track
   - Indirect path via A (C-A-D) or E (C-E-D)
   - Classification: **indirect**
3. **Apply K2 Edit**: 
   - CD track is absent → **add CD**
4. **Predict Post-Press Tracks**: 
   - Original tracks: AB, AC, AD, AE, BC, BD, CE, DE
   - After adding CD: AB, AC, AD, AE, BC, BD, CE, DE, **CD**

## Cautions
- Assumes consistent button behavior (toggle CD track)
- Requires accurate initial connectivity analysis
- No other tracks are modified besides CD

Current observations and environment feedback always override this skill.