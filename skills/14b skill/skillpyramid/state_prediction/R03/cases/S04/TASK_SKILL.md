# Track Modification Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press in a 5-station network (A-E), based on the inspection pair's pre-press relationship (direct/indirect/disconnected).

## Possible Strategies
1. Identify the button's assigned inspection pair (K1=AB, K2=CD, K3=BE)
2. Determine the pre-press relationship between the inspection pair's stations
3. Apply rule-based edit based on the relationship and button:
   - Direct: Remove the inspection pair's track (if applicable)
   - Indirect: Remove a track connected to one of the pair's stations
   - Disconnected: Add a track connecting one of the pair's stations to another station

## Retrieved Lessons
- **state-prediction-r03-h02**: K2 removes BD when CD is indirectly connected (via B)
- **state-prediction-r03-h05**: K2 removes BD when CD is disconnected
- **track-modification-abstract-r03**: Direct relationships trigger removal of the inspection pair's track
- **state-prediction-r03-h04**: K2 adds CD when CD is disconnected (contradicts other rules)

## Execution Checklist
1. **Identify inspection pair**: For K2, the pair is CD
2. **Check current tracks**: CD is present in the before state (AB, AC, AD, BD, BE, CD, DE)
3. **Classify relationship**: CD is directly connected (direct)
4. **Apply rule**: 
   - Based on **state-prediction-r03-h02** and **track-modification-abstract-r03**, when the inspection pair is direct, the button removes the direct track
   - Confirm CD is removed
5. **Generate new map**: Remove CD from the before state

## Cautions
- No explicit rule exists for K2 when CD is direct in retrieved skills
- Assumed rule (remove direct track) may not match actual behavior
- Conflicting rules exist (e.g., **state-prediction-r03-h04** suggests adding CD when disconnected)
- Always verify against environment feedback if available

Current observations and environment feedback always override this skill.