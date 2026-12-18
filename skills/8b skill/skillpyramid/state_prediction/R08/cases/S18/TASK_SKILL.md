# Button Press Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. Verify direct track existence between inspection pair stations (AB for K1)
2. Check for indirect connections through other stations if direct track is absent
3. Confirm disconnection status if no routes exist
4. Apply toggle rule: remove existing track or add missing track
5. Update map state and reclassify relationships for affected pairs

## Retrieved Lessons
- Uses inspection pairs (AB, CD, BE) to determine track edits
- Classifies relationships based on track state and connectivity
- Preserves core rule: button presses toggle the inspection pair's track

## Execution Checklist
- **Identify Inspection Pair**: K1 is assigned to AB
- **Check Track Presence**: AB exists in current tracks
- **Classify Pre-Press Relationship**: Direct (track exists)
- **Apply Toggle Rule**: Remove AB track
- **Update Map State**: Remove AB from tracks
- **Validate Post-Press State**: Confirm AB is absent, other tracks remain

## Cautions
- Only toggles the inspection pair's track (AB)
- Relationships are classified based on the inspection pair's track state
- Current track state overrides all prior assumptions
- Track undirectedness (AB = BA) is inherently considered

Current observations and environment feedback always override this skill.