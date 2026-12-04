# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press and classify the relationship between the inspection pair stations before the press.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K3 → BE)
2. Check if the direct track between the pair exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pre-press relationship as direct, indirect, or disconnected

## Retrieved Lessons
- The track-toggle-inspection-pair skill confirms that buttons only affect their assigned inspection pair's direct track (BE for K3)
- State-prediction-r11-h11 shows that K3 toggles BE directly when it's the only track involved
- Anomalies in other skills (like step 6 adding AC instead of BE) are likely environment-specific errors, not general rules

## Execution Checklist
1. Confirm the inspection pair for K3 is BE
2. Check current tracks: BE is absent
3. Toggle BE: Add BE to the track list
4. Classify pre-press BE relationship:
   - No direct track exists
   - Indirect paths exist (B-D-E and B-D-A-E)
5. Final track map: AC, AD, AE, BD, CE, DE, BE

## Cautions
- Same button may have different effects based on initial state (though this skill assumes consistent toggle behavior)
- Must verify connectivity paths for classification (indirect if multiple routes exist)
- Anomalies in other skills suggest potential environment-specific errors that may require validation

Current observations and environment feedback always override this skill.