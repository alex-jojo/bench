# Predict Track Edit After Button Press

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
- From "button-effect-relationship-map": When inspection pair BE is in a direct relationship (track BE exists), pressing K3 removes the BE track. All other tracks remain unchanged.

## Execution Checklist
1. Verify current tracks include BE (direct connection between B and E)
2. Confirm K3's inspection pair is BE
3. Apply rule: Remove BE track (direct relationship)
4. Ensure no other tracks are modified

## Cautions
- Assumes consistent edit patterns across states as defined in rule tables
- Requires accurate relationship classification (direct/indirect/disconnected)
- Does not account for potential rule exceptions not described in retrieved lessons

Current observations and environment feedback always override this skill.