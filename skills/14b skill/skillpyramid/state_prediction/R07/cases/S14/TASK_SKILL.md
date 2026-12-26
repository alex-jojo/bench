# Track Edit Prediction for K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from pressing K3, based on the pre-press relationship state of the BE inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K3: BE)
2. Determine the pre-press relationship state of BE (direct/indirect/disconnected)
3. Apply the relationship-specific rule for K3:
   - **Direct**: Remove the BE track
   - **Indirect**: Remove a track in the indirect path
   - **Disconnected**: Add a track to create indirect connectivity

## Retrieved Lessons
- From "button-effect-relationship-map": When inspection pair is in direct state, the action is to remove the inspection pair's track. For K3, this means removing BE when it is direct.

## Execution Checklist
1. Verify current track map contains BE (direct connection exists)
2. Confirm K3's inspection pair is BE
3. Apply rule: Remove BE track from the map
4. Ensure all other tracks remain unchanged

## Cautions
- This skill assumes the rule "Direct → Remove inspection pair track" applies consistently for K3
- Requires explicit rule table for precise edit determination
- Does not account for potential indirect connections formed by other tracks after removal

Current observations and environment feedback always override this skill.