# Button Press Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the connectivity classification (direct/indirect/disconnected) between station pair AB after pressing K1, considering track modifications and existing network topology.

## Possible Strategies
1. Toggle AB track presence using track-toggle-mechanism
2. Analyze updated track state for direct connection
3. Evaluate indirect paths through remaining tracks
4. Classify based on connectivity rules

## Retrieved Lessons
- **track-toggle-mechanism**: K1 toggles AB track presence/absence
- **connectivity rules**: Direct connection requires AB track; indirect requires alternative paths
- **path analysis**: Check for alternative routes through AD/BD, AE/BE, BC/CE networks

## Execution Checklist
1. Confirm current AB track state (present in initial observation)
2. Toggle AB track (remove it as per K1 action)
3. Verify remaining tracks: AD, AE, BC, BD, BE, CE
4. Check for alternative paths:
   - A-D-B (AD + BD)
   - A-E-B (AE + BE)
   - A-D-C-B (AD + DC + BC)
   - A-E-C-B (AE + EC + BC)
5. Classify as indirect (no direct track but multiple alternative paths exist)

## Cautions
- Toggling AB may create new indirect connections
- Ensure no unintended track modifications outside inspection_pairs
- Verify all alternative paths are valid in current track configuration

Current observations and environment feedback always override this skill.