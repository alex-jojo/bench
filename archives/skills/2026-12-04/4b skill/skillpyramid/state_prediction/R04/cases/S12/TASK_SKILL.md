# Predict Track Map After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the station pair CD based on connectivity (direct, indirect, or disconnected).

## Possible Strategies
1. **Analyze initial track configuration**: Check if CD is present before the press.
2. **Apply K2 button action**: Toggle the CD track (remove if present, add if absent).
3. **Classify CD relationship**: Determine if C and D are directly connected, indirectly connected, or disconnected.

## Retrieved Lessons
- **Button K2 (CD)** toggles the track between C and D (state-prediction-r04-h19).
- **State-dependent effects**: Button actions may vary based on current track configuration (state-prediction-r04-h03).
- **Track removal/addition**: Pressing K2 removes CD if it exists (initial state includes CD).

## Execution Checklist
- **Current track state**: CD is present in the initial map.
- **Apply K2 action**: Remove CD (toggling from presence to absence).
- **Check connectivity**: After removing CD, check if C and D are connected via other stations (A, B, E).

## Cautions
- **Button inconsistency**: While K2 is mapped to CD, the trajectory shows conflicting effects (e.g., removing BD or AB). However, the problem states "same button and relationship always select the same edit," so prioritize CD toggling.
- **Indirect connections**: After CD is removed, C and D remain connected via A (AC-AD) or E (CE-DE), making their relationship indirect.
- **Environment feedback**: Current observations always override predictions; adapt if unexpected outcomes occur.

Current observations and environment feedback always override this skill.