# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as **direct** (track exists) or **disconnected** (track absent) before a button press, based on the toggle operation's effect.

## Possible Strategies
1. Verify initial track presence for the assigned pair using the current map state
2. Apply the toggle operation to the target track (add/remove)
3. Assess connectivity state post-toggle by checking direct track presence

## Retrieved Lessons
- The button press toggles the track's presence: if AB exists before K1 press, it will be removed afterward
- Direct classification depends solely on the presence of the direct track, not indirect routes
- The current map includes AB, AC, AD, AE, BC, BD, BE, CD tracks

## Execution Checklist
- Confirm AB track exists in the current map state (it does)
- Apply K1 button press to toggle AB track (removal)
- Post-toggle, AB track will be absent
- Before toggle, AB track exists → classification is **direct**

## Cautions
- This classification only applies to the direct track between stations
- Indirect connections through other tracks (e.g., A-B via C/D) are not considered for classification
- Button presses deterministically add/remove tracks, but may affect overall connectivity
- Always verify the current track state before applying any toggle operations

Current observations and environment feedback always override this skill.