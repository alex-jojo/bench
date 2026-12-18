# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button, classifying the pre-press relationship of the inspection pair and applying the toggle operation.

## Possible Strategies
1. **Pre-Press Relationship Check**: Use track presence analysis to determine if the inspection pair (AB for K1) is direct, indirect, or disconnected.
2. **Apply Toggle Action**: Add or remove the inspection pair's track based on its current presence.
3. **Post-Press Classification**: Re-evaluate connectivity after the track change.

## Retrieved Lessons
- **K1 (AB) Toggle**: Always toggles the AB track. Pre-press classification uses track-presence-and-connectivity-checker to determine indirect connectivity.
- **Track Addition Logic**: If AB is absent and stations are indirectly connected via C/D, pressing K1 adds AB, creating a direct connection.
- **State Consistency**: Ensure track changes only affect the inspection pair's track, preserving other tracks (AC, AD, BC, BD, CD, CE, DE).

## Execution Checklist
- **Pre-Press Check**: Confirm AB is absent and stations A/B are indirectly connected via C/D.
- **Apply K1**: Add AB track to the map.
- **Post-Press Map**: Include all original tracks plus AB. Classify AB as direct.

## Cautions
- Assumes consistent toggle behavior for K1. 
- Requires accurate initial connectivity analysis. 
- No side effects from other tracks (e.g., DE remains unchanged).

Current observations and environment feedback always override this skill.