# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press and classify the assigned pair's relationship before the press.

## Possible Strategies
1. Identify the button's assigned station pair (K1=AB, K2=CD, K3=BE)
2. Check if the pair has an existing direct track in the current map
3. Toggle the track's presence (add if absent, remove if present)
4. Classify the pair's connectivity state before the toggle:
   - direct: track exists
   - indirect: connected via other stations
   - disconnected: no connection

## Retrieved Lessons
- The `toggle-inspection-pair-track` skill confirms that button presses toggle the direct track between their assigned pair (add if absent, remove if present)
- State prediction patterns show that classification must be done before the toggle operation
- Button effects depend on the initial state, with same action having different outcomes in different contexts

## Execution Checklist
1. Identify the pressed button (K2 in this case)
2. Check if CD track exists in the current map:
   - Current tracks: AC, AE, BC, BD, BE, CE, DE
   - CD track is absent
3. Toggle the CD track (add it to the map)
4. Classify CD relationship before toggle:
   - C connected to B (BC)
   - D connected to B (BD)
   - C and D connected through B → indirect

## Cautions
- Button effects depend on initial state; same action can have different outcomes in different contexts
- Must verify connectivity classification separately from toggle operation
- Only the direct track between the inspection pair is toggled; other tracks remain unchanged

Current observations and environment feedback always override this skill.