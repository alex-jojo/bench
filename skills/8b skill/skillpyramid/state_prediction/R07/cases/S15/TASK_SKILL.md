# Button K3 Track Relationship Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship (direct/indirect/disconnected) between BE stations before applying the K3 button press, using track toggling and connectivity analysis.

## Possible Strategies
1. Confirm BE track presence in current state (it exists)
2. Apply K3 button press to toggle BE track (removing it)
3. Analyze connectivity after removal to determine post-press state
4. Classify pre-press relationship based on original track presence

## Retrieved Lessons
- Uses toggle-inspection-pair-track to maintain map state consistency
- Validates relationship classification against updated map state
- Assumes inspection pair tracks are the only modified elements

## Execution Checklist
- Verify BE track exists in current tracks (confirmed: present)
- Apply K3 button press to toggle BE track (removal)
- Check connectivity after removal: B connected to A/D, E connected to A → indirect path via A
- Classify pre-press relationship: direct (BE track exists)

## Cautions
- Assumes consistent button-action mapping (K3→BE)
- Requires accurate initial track state verification
- Post-press analysis shows indirect connectivity but pre-press classification remains direct

Current observations and environment feedback always override this skill.