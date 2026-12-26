# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K3: BE)
2. Determine the pre-press relationship state of the inspection pair
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K3 removes BE when direct)
   - **Indirect**: Remove a track in the indirect path
   - **Disconnected**: Add a track to create an indirect connection

## Retrieved Lessons
- "button-effect-relationship-map" establishes that direct relationships trigger removal of the inspection pair's track, indirect relationships trigger removal of an indirect path track, and disconnected relationships trigger addition of a connecting track.

## Execution Checklist
1. Confirm current tracks: AB, AE, BC, BD, BE, CD, CE, DE
2. Identify K3's inspection pair: BE
3. Check BE relationship state: Direct (BE track exists)
4. Apply rule: Remove BE track
5. Final track list: AB, AE, BC, BD, CD, CE, DE

## Cautions
- Same action may have different effects in different states
- Requires explicit rule table for deterministic outcomes
- Always verify the pre-press relationship state before applying rules

Current observations and environment feedback always override this skill.