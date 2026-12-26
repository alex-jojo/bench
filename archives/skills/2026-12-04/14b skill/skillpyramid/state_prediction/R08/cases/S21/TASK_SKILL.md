# Predict Track Toggle Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after a button press, focusing on the inspection pair assigned to the pressed button.

## Possible Strategies
1. Classify initial relationship between inspection pair (direct/indirect/disconnected)
2. Toggle the track between the pair based on pre-press connectivity
3. Reassess connectivity post-toggle considering alternative paths

## Retrieved Lessons
- Toggle tracks based on pre-press connectivity state (button-toggle-inspection-pair-track)
- Provisional skill for button press effects on track states (state-prediction-r08-h17)
- Toggle tracks between inspection pairs based on station relationships (state-prediction-r08-h08)

## Execution Checklist
1. Check if inspection pair (AB for K1) has a direct track in current state
   - Current tracks include AB → direct relationship
2. Apply toggle operation:
   - Remove AB track (direct → disconnected)
   - No other tracks are modified
3. Final track map: All original tracks except AB

## Cautions
- Same button may have different effects depending on initial connectivity state
- Must verify alternative paths post-toggle if needed
- Anomalies (e.g., K2 adding AC instead of CD) are unresolved but do not invalidate core toggle logic

Current observations and environment feedback always override this skill.