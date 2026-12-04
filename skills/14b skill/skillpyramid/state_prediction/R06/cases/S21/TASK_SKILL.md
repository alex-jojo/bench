# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press, classifying the relationship of the inspection pair before the press.

## Possible Strategies
1. Identify the button's assigned track pair (K1=AB, K2=CD, K3=BE)
2. Check if the track exists in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the relationship type of the inspection pair before the press:
   - Direct: Track exists between the pair
   - Indirect: Connected through other stations
   - Disconnected: No connection exists

## Retrieved Lessons
- K1 (AB) toggles the AB track directly when present (state-prediction-r06-h17)
- K1 may add CD when AB is absent (state-prediction-r06-h04), but this appears to be state-dependent
- K3 reliably toggles BE via button-toggle-be-track (multiple skills)
- Button effects depend on current state (state-prediction-r06-h04, state-prediction-r06-h17)

## Execution Checklist
1. Confirm the button's assigned pair (K1=AB)
2. Check current track list for AB presence
3. Toggle AB's presence:
   - If present: Remove AB
   - If absent: Add AB
4. Classify AB relationship before press:
   - Direct (AB exists in before state)
   - Indirect (AB not present but connected via other stations)
   - Disconnected (no connection between A and B)

## Cautions
- Button effects depend on current state; same button may add/remove tracks differently based on initial configuration
- Some trajectories show inconsistent behavior (e.g., K1 affecting CD when AB is absent)
- Always verify classification based on actual connectivity, not just direct track presence

Current observations and environment feedback always override this skill.