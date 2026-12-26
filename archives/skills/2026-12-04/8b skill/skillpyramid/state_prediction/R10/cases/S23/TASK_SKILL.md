# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct (track exists) or disconnected (track absent) before a button press, based on the toggle operation's effect.

## Possible Strategies
1. Check if the track between the pair exists in the current map
2. Classify as direct if track exists, disconnected if absent
3. Ignore indirect routes for classification purposes

## Retrieved Lessons
- Use track presence to determine direct/indirect/disconnected relationships
- Button presses toggle the specified track deterministically
- Only apply to tracks in inspection_pairs

## Execution Checklist
- Verify current track existence for inspection pair AB
- Confirm track presence in initial observation
- Classify as direct when track exists
- Ignore indirect connections for classification

## Cautions
- Assumes button action will toggle the specified track
- Requires accurate current track state input
- Same button may have different effects in different states
- Does not account for indirect connections formed by other tracks

Current observations and environment feedback always override this skill.