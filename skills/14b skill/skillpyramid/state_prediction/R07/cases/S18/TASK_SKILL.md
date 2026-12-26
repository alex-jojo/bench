# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Determine the pre-press relationship state of the inspection pair
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K1 removes AB when direct)
   - **Indirect**: Remove a track in the indirect path
   - **Disconnected**: Add a track to create an indirect connection

## Retrieved Lessons
The "button-effect-relationship-map" skill establishes that for K1, a direct relationship (AB present) triggers removal of AB. This aligns with the observed track configuration where AB is explicitly present.

## Execution Checklist
1. Confirm current tracks include AB (direct relationship for K1)
2. Apply rule: Remove AB from the track list
3. Verify no other tracks are modified (all other tracks remain as-is)

## Cautions
- This assumes the rule "Direct → Remove inspection pair track" applies to K1
- No rule table was explicitly provided, so default patterns from retrieved skill are used
- If AB were not present, the relationship would be disconnected and the edit would change

Current observations and environment feedback always override this skill.