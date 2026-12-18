# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state and pre-press relationship classification for inspection pairs after a button press.

## Possible Strategies
1. Verify current track existence for inspection pair (CD)
2. Classify relationship based on connectivity (direct/indirect/disconnected)
3. Apply toggle operation to inspection pair's track
4. Predict resulting track configuration and relationship state

## Retrieved Lessons
- Inspection pair K2 corresponds to station pair CD
- Current tracks: AB, AC, AD, BC, BD, CE, DE (CD is absent)
- Relationship classification depends on full track network, not just direct connections

## Execution Checklist
- Confirm CD track is absent from current state
- Verify indirect connectivity through alternate routes (C-A-D, C-B-D)
- Apply toggle operation to add CD track
- Update track map to include CD
- Classify pre-press relationship as indirect (no direct track but connected via A/B)

## Cautions
- Only modify the inspection pair's track (CD)
- Relationship classification must consider all existing tracks
- Ensure no unintended edits to non-inspection-pair tracks
- Preserves the core rule: button presses toggle the inspection pair's track

Current observations and environment feedback always override this skill.