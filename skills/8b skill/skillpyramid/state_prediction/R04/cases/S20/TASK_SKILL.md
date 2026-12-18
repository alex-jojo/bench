# Button Toggle Track with Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 and classify the pre-press relationship between stations C and D.

## Possible Strategies
1. Check if the CD track exists in the current map
2. Classify the pre-press relationship (direct/indirect/disconnected) based on connectivity
3. Apply K2's toggle action (add/remove CD track)
4. Predict the updated track map after the change

## Retrieved Lessons
- Use inspection pair mapping to identify target track (CD for K2)
- Classify relationships based on track presence and connectivity
- Toggle action adds/removes the inspection pair track
- Maintain other tracks unchanged

## Execution Checklist
- Confirm CD track is absent from current map (AB, AC, AD, AE, BC, BD, CE, DE)
- Verify indirect connectivity between C and D through AC/BC and AD/BD
- Apply K2 action to add CD track
- Update track map with new CD track

## Cautions
- Assume same button-relationship mapping across states
- Verify connectivity through multiple paths when track is absent
- No observed disconnected cases in this configuration

Current observations and environment feedback always override this skill.