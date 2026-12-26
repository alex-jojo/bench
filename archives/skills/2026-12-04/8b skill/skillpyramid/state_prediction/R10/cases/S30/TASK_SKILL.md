# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct, indirect, or disconnected before a button press based on track presence/absence and inspection pair assignments.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K3 → BE)
2. Check if the direct track between the pair exists in the current map state
3. Classify as "direct" if the track exists, "disconnected" if it doesn't (ignoring indirect routes)

## Retrieved Lessons
- Use track presence/absence to determine connectivity state before toggle
- Only apply to tracks in inspection_pairs
- Assume deterministic toggle behavior for K3 (BE)

## Execution Checklist
- Verify current tracks include BE (yes, per initial observation)
- Confirm no indirect routes are considered for classification
- Output "direct" since BE track exists pre-press

## Cautions
- Does not account for indirect connections formed by other tracks
- Assumes button press will toggle the inspection pair's track
- Current observations override all precomputed states

Current observations and environment feedback always override this skill.