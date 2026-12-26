# Predict Track Edit After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a button press (K1, K2, or K3) by applying relationship-specific rules to the inspection pair assigned to the button.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Classify the pre-press relationship state of the inspection pair (direct/indirect/disconnected)
3. Apply the button-relationship rule from the rule table:
   - For K1: 
     - Direct → Remove AB
     - Indirect → Remove a track in the indirect path (e.g., AC)
     - Disconnected → Add a track connecting A to another station (e.g., AC)
4. Update the track configuration with the edit while preserving all other tracks

## Retrieved Lessons
The "button-effect-relationship-map" skill establishes that K1 removes AB when the inspection pair AB is in a direct state, which matches the current observation where AB is present.

## Execution Checklist
1. Confirm inspection pair for K1 is AB
2. Verify AB is present in the current track list (direct relationship)
3. Apply rule: Remove AB track
4. Maintain all other tracks (AC, AD, AE, BC, BD, BE, CD)
5. Output the updated track configuration

## Cautions
- Rules for indirect/disconnected states may vary contextually
- Always verify the inspection pair's pre-press relationship state
- Ensure edits only target the inspection pair's tracks unless indirect paths are involved

Current observations and environment feedback always override this skill.