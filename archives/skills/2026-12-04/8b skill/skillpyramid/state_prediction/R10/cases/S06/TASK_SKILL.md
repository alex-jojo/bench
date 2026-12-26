# Track Toggle Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after a single button press by analyzing the current track configuration and applying the toggle effect of the button press.

## Possible Strategies
1. Verify the current presence of the track for the inspection pair (CD for K2)
2. Classify the pre-press connectivity state using direct/indirect/disconnected criteria
3. Apply the button's toggle effect (add/remove the track)
4. Predict the resulting track configuration and connectivity states

## Retrieved Lessons
- **track-toggle-classification**: Determines station relationships based on track toggle state before a button press. Confirms classification matches track presence/absence before the button press. Assumes deterministic toggle behavior for K2 (CD).

## Execution Checklist
- **Current Tracks**: AB, AC, AE, BD, CE, DE
- **Button Press**: K2 (CD)
- **Track Presence Check**: CD is absent in current tracks
- **Pre-Press Classification**: 
  - Direct: Track exists → No (CD not present)
  - Indirect: No direct track but connected through others → Yes (C-E-D path exists)
  - Disconnected: No route → No (indirect route exists)
- **Toggle Effect**: K2 adds CD track
- **Post-Press Tracks**: AB, AC, AE, BD, CE, DE, CD
- **Post-Press Classification**: 
  - CD now has direct track → Direct
  - Other pairs retain original connectivity

## Cautions
- Assumes deterministic toggle behavior for K2 (CD)
- Connectivity analysis must account for indirect routes through other stations
- Current observations override all pre-configured assumptions

Current observations and environment feedback always override this skill.