# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track relationship (direct, indirect, disconnected) between a station pair before pressing a button, based on the current track map and toggle rules.

## Possible Strategies
1. Check if the inspection pair's track exists in the current map
2. If absent, verify if stations are connected via alternative routes
3. Classify based on track presence and connectivity

## Retrieved Lessons
- The inspection pair CD is assigned to K2, which toggles the CD track
- Current tracks include AB, AC, BC, BD, CE, DE (CD is absent)
- Stations C and D are connected via BC-BD path before CD is added

## Execution Checklist
- Confirm CD track is absent from current tracks
- Verify indirect path exists through BC and BD
- Classify as indirect before toggle action

## Cautions
- The classification is based solely on pre-press state
- Indirect paths may exist through multiple stations
- Button actions may alter connectivity based on current state

Current observations and environment feedback always override this skill.