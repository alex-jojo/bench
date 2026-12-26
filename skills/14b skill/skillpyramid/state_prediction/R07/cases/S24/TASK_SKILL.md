# Button Press Track Edit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K3: BE)
2. Determine the pre-press relationship state of the inspection pair (direct/indirect/disconnected)
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K3 removes BE when direct)
   - **Indirect**: Remove a track in the indirect path
   - **Disconnected**: Add a track to create an indirect connection

## Retrieved Lessons
- "button-effect-relationship-map" establishes that for K3, when the inspection pair (BE) is in a direct state, the operation is to remove the BE track.

## Execution Checklist
1. Verify current track map contains BE (direct relationship)
2. Confirm K3's rule for direct relationship: remove BE
3. Generate new track map by removing BE from the current tracks

## Cautions
- Requires explicit rule table for precise edit determination
- Assumes consistent button-relationship mappings across states
- Does not account for potential alternate paths or secondary effects

Current observations and environment feedback always override this skill.