# Track Prediction After K2 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track map changes after pressing K2 button, based on inspection pair CD's pre-press relationship

## Possible Strategies
1. Analyze current track configuration to determine CD relationship type
2. Apply rule-based edit based on relationship classification
3. Compute resulting track configuration by modifying only the target track

## Retrieved Lessons
- When CD is direct (track exists), K2 removes a track connected to D (e.g., AD in multiple observed cases)
- Relationship classification depends on direct track existence and connectivity
- The same button may have different effects based on pre-press state

## Execution Checklist
1. Confirm current tracks: AB, AC, AD, BD, BE, CD, DE
2. Classify CD relationship: Direct (CD track exists)
3. Apply rule: Remove track connected to D (AD in this case)
4. Resulting tracks: AB, AC, BD, BE, CD, DE

## Cautions
- Relationship classification must be accurate
- Assumes consistent rule application across states
- Depends on complete initial observation
- AD removal is based on observed patterns but not universally proven

Current observations and environment feedback always override this skill.