# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing inspection pair relationships and applying consistent edits while preserving other tracks.

## Possible Strategies
1. Identify the inspection pair relationship (direct/indirect/disconnected) before the button press using track-presence-connectivity-check
2. Determine the edit operation (add/remove) for the inspection pair based on its current presence
3. Apply the edit while preserving all other tracks
4. Predict the resulting track configuration and new relationships

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (state-prediction-r06-h20)
- Pre-press relationship classification uses track-presence-connectivity-check (state-prediction-r06-h14)
- Button presses only modify their inspection pair track (state-prediction-r06-h05)

## Execution Checklist
1. **Confirm current tracks**: AB, AC, AD, AE, BD, BE, CE, DE
2. **Check AB presence**: Track AB exists → direct relationship
3. **Apply K1 edit**: Toggle AB track → remove AB
4. **Preserve other tracks**: AC, AD, AE, BD, BE, CE, DE remain unchanged
5. **Predict new map**: Tracks become AC, AD, AE, BD, BE, CE, DE
6. **Classify new AB relationship**: No direct track, check indirect routes:
   - A connected to C/D/E (AC, AD, AE)
   - B connected to D/E (BD, BE)
   - No common connection between A and B → **disconnected**

## Cautions
- Always verify track presence before applying edits
- Other tracks remain unchanged during button presses
- Relationship classification depends on complete track state
- Toggling may create new indirect connections

Current observations and environment feedback always override this skill.