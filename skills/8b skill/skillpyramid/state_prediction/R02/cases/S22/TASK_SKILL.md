# Predict Track Edit for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 by analyzing the pre-press relationship of the inspection pair BE and applying the toggle operation.

## Possible Strategies
1. Verify current presence/absence of BE track
2. Classify BE relationship type before K3 press
3. Apply K3's toggle operation to BE track
4. Predict resulting track configuration

## Retrieved Lessons
- **K3 (BE)** toggles the BE track (from state-prediction-r02-h06 and button-toggle-inspection-track)
- **Pre-press relationship classification** depends on track presence and alternate routes (from button-toggle-inspection-track)
- **Toggle operation** removes existing tracks and adds absent tracks (from state-prediction-r02-h07)

## Execution Checklist
1. **Check BE Track Presence**: Confirm BE exists in current tracks
2. **Classify Relationship**: 
   - BE track exists → **Direct** relationship
   - No alternate route needed since direct track exists
3. **Apply Toggle**: 
   - Press K3 to remove BE track
   - Maintain all other tracks (AB, AE, BC, BD, CE, DE)
4. **Verify Outcome**: 
   - Post-press tracks = [AB, AE, BC, BD, CE, DE]
   - BE is removed

## Cautions
- Assumes consistent toggle behavior for K3 (only affects BE track)
- No alternate routes exist for BE in current state
- Current observation shows BE is present pre-press

Current observations and environment feedback always override this skill.