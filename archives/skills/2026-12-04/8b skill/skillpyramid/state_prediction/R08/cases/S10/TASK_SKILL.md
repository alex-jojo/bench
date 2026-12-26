# Track Toggle Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track connectivity state between inspected stations after pressing a button, considering the pre-press track map and toggle rules.

## Possible Strategies
1. Verify the pre-press presence of the inspection pair's track (CD for K2)
2. Analyze existing tracks for indirect connections between the pair
3. Simulate the toggle effect while maintaining other tracks unchanged

## Retrieved Lessons
- Use track-toggle-classification to determine pre-press relationship by checking: 
  - Direct connection (track exists)
  - Indirect connection (no direct track but paths exist)
  - Disconnected (no paths)

## Execution Checklist
- Confirm current tracks: AC, AE, BC, BD, BE, CE, DE
- Verify CD track is absent (not in initial observation)
- Check for indirect paths: 
  - C connected to B (BC)
  - B connected to D (BD)
  - Therefore, C-D connected via B
- Classify as indirect before toggle
- Press K2 to add CD track (toggle rule)

## Cautions
- Ensure no other track changes occur during toggle
- Verify indirect paths using only pre-press track state
- The classification is based solely on pre-press connectivity, not post-press state

Current observations and environment feedback always override this skill.