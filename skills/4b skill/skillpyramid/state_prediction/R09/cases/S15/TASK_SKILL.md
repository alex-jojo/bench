# Track Map Toggling Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 and classify the station pair BE before the press.

## Possible Strategies
1. **Identify the station pair for K3**: The inspection pair is BE.
2. **Check track presence**: BE is currently present in the track map.
3. **Toggle the track**: Pressing K3 removes BE (since it's already present).
4. **Classify the pair before the action**: BE has a direct track, so it is classified as "direct".

## Retrieved Lessons
- **Toggling Track Presence**: Pressing K3 (BE) toggles the presence of the track between BE. If present, it is removed.
- **Track Presence Determines Connectivity**: Before the press, BE has a direct track, so it is classified as "direct".

## Execution Checklist
- **Current Track State**: BE is present in the initial track map.
- **Button Press Effect**: Toggling BE removes it from the map.
- **Classification Before Action**: BE is directly connected by a track, so it is classified as "direct".
- **Final Track Map**: After pressing K3, BE is removed. The final tracks are AB, AD, AE, BC, BD, CD.

## Cautions
- Button press effects depend on the current track state. Verify that the same button always applies the same edit.
- Inconsistent behavior may occur for other buttons (e.g., K1, K2), but K3's effect is consistent in this scenario.
- Current observations and environment feedback always override this skill.