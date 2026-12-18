# Track Relationship Prediction Before Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the relationship (direct, indirect, disconnected) between inspection pair stations before applying a track toggle, using the known inspection pair and current map state.

## Possible Strategies
1. Identify the inspection pair (AB for K1)
2. Check if the direct track between the pair exists in the current map state
3. If not present, determine connectivity through other tracks
4. Classify as direct, indirect, or disconnected based on presence of routes

## Retrieved Lessons
- The inspection pair AB is associated with K1 (from inspection_pairs)
- Current tracks: AC, AD, AE, BC, BD, CD, DE (from initial_observation)
- The toggle-inspection-pair-track skill modifies only the inspection pair's track
- State prediction requires analyzing existing routes when direct track is absent

## Execution Checklist
- Confirm inspection pair AB is assigned to K1
- Verify AB track is absent from current tracks
- Check for indirect routes between A and B:
  - A-C-B (AC and BC present)
  - A-D-B (AD and BD present)
- Classify relationship as indirect (no direct track but indirect routes exist)

## Cautions
- Assumes no other tracks are modified outside the inspection pair
- Requires accurate initial state observation
- Does not account for potential indirect route disruptions

Current observations and environment feedback always override this skill.