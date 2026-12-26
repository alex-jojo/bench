# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press based on the inspection pair and current track state

## Possible Strategies
1. Identify inspection pair from button press (K1=AB, K2=CD, K3=BE)
2. Classify relationship state (direct/indirect/disconnected)
3. Apply toggle logic: remove track if direct, add track if indirect/disconnected
4. Update full track list with changes

## Retrieved Lessons
- When AB is indirect (connected via C/D), pressing K1 adds AB directly (as seen in H01 step 5)
- Direct relationships trigger track removal (H01 step 1: K2 removes CD)
- Disconnected relationships trigger track addition via intermediate stations (H01 step 4: K3 adds CE)

## Execution Checklist
1. Confirm current tracks: AC, AD, BC, BD, CD, CE, DE
2. Analyze AB relationship:
   - No direct AB track
   - A connected to C/D, B connected to C/D → indirect connection
3. Apply toggle logic for indirect relationship: add AB track
4. Maintain all other tracks unchanged

## Cautions
- Same button may have different effects based on initial track state
- Verify connectivity classification before applying toggle logic
- Some edge cases show inconsistent behavior (e.g., K1 removing AC in H01 step 2)

Current observations and environment feedback always override this skill.