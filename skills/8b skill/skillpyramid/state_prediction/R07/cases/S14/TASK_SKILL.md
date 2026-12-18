# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predicts the track map state and pre-press relationship classification after pressing a button that toggles an inspection pair track.

## Possible Strategies
1. Identify the inspection pair for the pressed button (K3 → BE)
2. Check current track presence for BE
3. Apply toggle operation to BE track
4. Analyze connectivity for BE pair pre-press

## Retrieved Lessons
- Uses toggle-inspection-pair-track for deterministic track modifications
- Classifies relationships based on direct/indirect connectivity
- Maintains map state consistency during toggling

## Execution Checklist
- Confirm inspection pair BE for K3 button
- Verify BE track is present in current state (yes)
- Apply toggle operation to remove BE track
- Check connectivity for BE pair before removal:
   - Direct track exists (BE present)
   - No other routes between B and E
- Document pre-press relationship classification as direct

## Cautions
- Assumes inspection pair tracks are the only modified elements
- Requires accurate initial track observation
- No indirect connections affect the classification

Current observations and environment feedback always override this skill.