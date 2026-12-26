# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after button presses, with classification of pre-press relationships

## Possible Strategies
Toggle the track between the button's assigned pair (K1: AB), then update the full track map while preserving all other tracks. Classify the pair's connection status before the toggle.

## Retrieved Lessons
- Toggle Track Between Assigned Pair (state-prediction-r02-h03): Buttons modify only their assigned pair's track by toggling presence (add if absent, remove if present)
- Provisional Skill for Inspection Pairs (state-prediction-r02-h13): Pre-press classification depends on direct track existence between the pair

## Execution Checklist
1. Identify button-assigned pair: K1 → AB
2. Check current tracks: AB is present
3. Toggle AB track: Remove AB (since it's present)
4. Maintain all other tracks: AC, AD, AE, BC, BD, BE, CE, DE remain unchanged
5. Classify pre-press relationship: Direct (AB track exists)

## Cautions
- Ensure only AB is modified, no other tracks
- Classification must reflect pre-press state only
- Verify toggle direction consistency for K1 (remove when present)
- Do not assume other buttons' effects for this task

Current observations and environment feedback always override this skill.