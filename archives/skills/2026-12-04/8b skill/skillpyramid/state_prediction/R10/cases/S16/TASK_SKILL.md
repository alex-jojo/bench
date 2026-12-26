# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct, indirect, or disconnected based on track toggle state before a button press.

## Possible Strategies
1. Check if the track between the pair exists in the current map
2. Determine if the button press will toggle the track's presence
3. Analyze connectivity through alternative routes if the direct track is absent

## Retrieved Lessons
- Use track presence/absence to determine direct connectivity
- Assume button presses deterministically add/remove tracks
- Consider indirect routes when direct track is absent

## Execution Checklist
- Verify current track presence for the assigned pair (AB)
- Confirm button press action (K1) toggles the track
- Check for alternative routes between stations if direct track is removed

## Cautions
- Assumes deterministic toggle behavior for K1 (AB)
- Requires accurate initial track state observation
- Does not account for indirect connections formed by other tracks

Current observations and environment feedback always override this skill.