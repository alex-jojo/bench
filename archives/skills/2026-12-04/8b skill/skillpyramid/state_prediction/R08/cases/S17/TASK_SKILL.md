# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. Verify current track existence between assigned pair (AB)
2. Check for alternative routes between stations
3. Determine connectivity category based on pre-press state

## Retrieved Lessons
- Use track existence checks and connectivity analysis to determine relationship type
- Only the track for the inspection pair is toggled; other tracks remain unchanged
- Indirect paths are determined by the presence of other tracks in the map

## Execution Checklist
- Confirm inspection pair (AB) and button (K1) assignment
- Verify AB track exists in current map (it does)
- Check for alternative routes between A and B (multiple exist, but irrelevant for direct classification)
- Classify as "direct" since track exists between pair

## Cautions
- Classification must occur pre-press; button press will remove AB track
- The same button press may have different effects based on current state
- Focus only on the inspection pair's track and pre-press connectivity

Current observations and environment feedback always override this skill.