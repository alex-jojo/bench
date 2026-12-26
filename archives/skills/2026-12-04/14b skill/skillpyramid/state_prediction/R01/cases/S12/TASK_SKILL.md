# Predict Track Toggle After Action

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after toggling the direct track between a button's assigned inspection pair, while classifying the relationship of that pair before the toggle.

## Possible Strategies
1. Identify the inspection pair for the button action (K2 → CD)
2. Check if the direct track between the pair exists in the current state
3. Toggle the track's presence (add if absent, remove if present)
4. Maintain all other tracks unchanged
5. Classify the relationship (direct/indirect/disconnected) of the pair before the toggle

## Retrieved Lessons
- The toggle-inspection-pair-track skill confirms that button presses toggle the direct track between their assigned pair (add if absent, remove if present)
- State-prediction-r01-h08 shows that K2 (CD) toggles the CD track when present, though earlier inconsistencies suggest verification is needed
- State-prediction-r01-h10 emphasizes evaluating the pre-press relationship to determine the toggle action

## Execution Checklist
1. Confirm the button action (K2) maps to inspection pair CD
2. Check if CD is present in the current track list
3. Remove CD from the track list (since it's present)
4. Maintain all other tracks (AB, AC, AD, BD, BE, CE, DE)
5. Classify the CD pair as "direct" before the toggle (since CD was present)

## Cautions
- The same action may have different effects in different states (though this instance guarantees consistent behavior)
- Verify current track presence before toggling to avoid errors
- Ensure no other tracks are modified beyond the inspection pair's direct connection

Current observations and environment feedback always override this skill.