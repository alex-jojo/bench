# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a button press (K1, K2, or K3) by toggling the direct track between the button's assigned inspection pair. Also classify the relationship between the pair before the press.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1=AB, K2=CD, K3=BE)
2. Check if the direct track between the pair exists in the current map
3. Toggle the track (add if absent, remove if present)
4. Classify the relationship between the pair before the press:
   - direct: track exists
   - indirect: no direct track but connected through other stations
   - disconnected: no route exists

## Retrieved Lessons
- The `toggle-inspection-pair-track` operation confirms that pressing a button toggles the direct track between its assigned pair (add if absent, remove if present)
- Inconsistent cases (e.g., K3 removing DE instead of toggling BE) suggest potential data errors or untested edge cases, but the core toggle mechanism is validated in multiple instances
- Classification requires checking both direct track presence and indirect connectivity through other stations

## Execution Checklist
1. Identify the button's assigned pair (K3 → BE)
2. Check if BE exists in the current tracks (initial tracks: AB, AC, AD, AE, BC, CE, DE → BE absent)
3. Toggle BE: add it to the track list
4. Classify BE relationship before press:
   - Direct track: No (BE absent)
   - Indirect connectivity: Yes (B-C-E via BC and CE)
   - Final classification: indirect

## Cautions
- Same button may have different effects based on initial state (e.g., K3 removing DE in some cases)
- Always verify current track presence before toggling
- Indirect connectivity must be checked separately from direct track presence
- Conflicts in some retrieved skills suggest potential data inconsistencies require further validation

Current observations and environment feedback always override this skill.