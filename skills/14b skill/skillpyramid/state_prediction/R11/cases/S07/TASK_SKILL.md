# Track Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) given the current state of tracks.

## Possible Strategies
1. Analyze current track connectivity for BE pair
2. Classify pre-press relationship (direct/indirect/disconnected)
3. Apply K3's rule for that relationship state
4. Update track map with resulting edit

## Retrieved Lessons
- From state-prediction-r11-h19: K3 removes CE when BE is indirectly connected via D-C-E
- From state-prediction-r11-h05: K3 removes CE when BE is disconnected and adds AE when disconnected
- From state-prediction-r11-h15: K3 removes CE when BE is indirectly connected via D-C-E and removes DE when BE is indirectly connected via D-E

## Execution Checklist
1. Check current tracks: AC, AD, AE, BD, CE, DE
2. Determine BE relationship:
   - B connected to D (BD)
   - D connected to E (DE)
   - E connected to C (CE)
   - B-E connection is indirect (via D-E)
3. Apply K3 rule for indirect BE:
   - Based on state-prediction-r11-h15, remove track DE (part of B-D-E indirect path)
4. Resulting tracks: AC, AD, AE, BD, CE

## Cautions
- Rules for K3 are based on limited observations and may vary
- Track removal depends on indirect path configuration
- Always verify with current observation before applying rules

Current observations and environment feedback always override this skill.