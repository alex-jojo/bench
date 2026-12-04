# Track Toggle Prediction for Inspection Pairs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1-K3) that toggles the inspection pair's track based on their pre-press relationship state (direct/indirect/disconnected).

## Possible Strategies
1. Identify the inspection pair assigned to the button press (K3 → BE)
2. Check if the inspection pair has a direct track (BE exists in current tracks)
3. Toggle the track state (remove BE if direct, add BE if indirect/disconnected)
4. Verify connectivity between the pair after toggle to determine new relationship classification
5. Handle edge cases: K3 may add CE instead of BE when B-E are disconnected

## Retrieved Lessons
- From state-prediction-r05-h01: Direct relationships (track exists) result in track removal, disconnected relationships trigger indirect connectivity via intermediate stations
- From toggle-inspection-pair-track: Core logic for track toggling based on relationship state
- From state-prediction-r05-h07: K3 (BE) may add CE instead of BE when B-E are disconnected (edge case)

## Execution Checklist
1. Confirm inspection pair for K3 is BE
2. Check if BE track exists in current tracks (yes)
3. Remove BE track from the map
4. Verify remaining connectivity between B and E:
   - B connected to C (BC), D (BD)
   - C connected to D (CD), E (CE)
   - D connected to E (DE)
   - A connected to E (AE)
5. Determine new relationship classification:
   - B → C → E (via C)
   - B → D → E (via D)
   - Relationship becomes indirect (connected via other stations)
6. Final track map: All original tracks except BE

## Cautions
- Same button may have different effects based on initial state (remove track for direct, add track for disconnected)
- Need to verify connectivity after toggle to determine new relationship classification
- K3 may have edge case behavior (add CE instead of BE) when B-E are disconnected, but this does not apply here

Current observations and environment feedback always override this skill.