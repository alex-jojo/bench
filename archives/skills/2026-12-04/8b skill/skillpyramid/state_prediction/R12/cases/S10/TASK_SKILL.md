# Track State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the classification (direct/indirect/disconnected) of a station pair before a button press by analyzing the current track configuration and connectivity.

## Possible Strategies
1. Check if the inspection pair track (CD for K2) exists in the current map state
2. If absent, evaluate indirect connectivity through other stations
3. Use track-relationship-checker to determine the relationship type

## Retrieved Lessons
- K2 (CD) toggles the CD track: if absent, adding it creates a direct connection
- Indirect connections exist if stations are linked through other tracks
- Current tracks: AC, AE, BC, BD, BE, CE, DE

## Execution Checklist
- Verify CD track absence in current tracks
- Check for indirect routes: C-B-D (BC and BD exist)
- Classify as indirect since no direct track but connected through B

## Cautions
- Button effects depend on current state; indirect routes may exist even without direct track
- Ensure complete map state analysis before classification

Current observations and environment feedback always override this skill.