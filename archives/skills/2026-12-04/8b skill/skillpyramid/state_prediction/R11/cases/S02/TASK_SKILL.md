# Predict Track State After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and classify the relationship between stations after pressing a button, using toggle operations and connectivity analysis.

## Possible Strategies
1. Identify the track associated with the pressed button (K2 → CD)
2. Toggle the presence of that track (remove CD)
3. Analyze connectivity between the inspected pair (CD) in the modified map

## Retrieved Lessons
- **Track Toggling**: Only the inspection pair track (CD) is modified by the button press. Other tracks remain unchanged.
- **Connectivity Analysis**: After removing CD, check for alternative paths between C and D using existing tracks (AC, AD, BE, BD, AB, CE).
- **Classification Rules**: 
  - Direct: Track exists between the pair
  - Indirect: No direct track but connected through other stations
  - Disconnected: No path exists between stations

## Execution Checklist
- **Input**: Current tracks [AB, AC, AD, BD, BE, CD, CE], button K2 (CD)
- **Action**: Remove CD track (toggle operation)
- **Post-Action Check**: 
  - Verify CD track is absent
  - Confirm connectivity between C and D via existing tracks (AC-AD, AC-CE-BE-BD, etc.)
- **Classification**: 
  - C and D are connected through A (C-A-D) → **indirect**

## Cautions
- The same button may have different effects in different states (e.g., removing CD when it's present)
- Connectivity analysis must account for all existing tracks, not just the inspection pair
- Alternative routes may exist even if the direct track is removed

Current observations and environment feedback always override this skill.