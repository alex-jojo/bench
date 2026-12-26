# Track Edit Prediction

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
- "button-effect-relationship-map" establishes that K1 removes AB when the inspection pair AB is in a direct state.

## Execution Checklist
1. Verify current track map contains AB (direct connection for K1's inspection pair)
2. Confirm K1's rule for "direct" relationship is to remove AB
3. Remove AB from track list while preserving AC, AD, AE, BD

## Cautions
- Rules for indirect/disconnected states may involve different tracks
- Always verify pre-press relationship state before applying edits
- Assumes consistent button behavior across states as per provided rules

Current observations and environment feedback always override this skill.