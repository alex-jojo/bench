# Track Edit Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: A direct track exists between the pair
   - Indirect: No direct track, but connected through other stations
   - Disconnected: No route connects the stations
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track
   - **Indirect**: Remove a track in the indirect path
   - **Disconnected**: Add a track to create an indirect connection

## Retrieved Lessons
- From "button-effect-relationship-map": 
  - For K1, when the inspection pair (AB) is in an indirect state, the edit is to remove a track in the indirect path (e.g., AD or AC).
  - Indirect relationships require removing a track that forms part of the existing indirect connection between the pair.

## Execution Checklist
1. Analyze current tracks for AB connectivity:
   - Direct: Check if AB exists
   - Indirect: Check if A and B are connected via other stations (e.g., AC-BC or AD-BD)
   - Disconnected: No connection exists
2. For K1 with indirect AB relationship:
   - Remove a track in the indirect path (e.g., AD or AC)
3. Update the track map by removing the identified track

## Cautions
- Exact track targets may vary based on context (e.g., K1 adds CE or AC depending on state)
- Rules for indirect relationships may involve removing tracks not directly in the inspection pair
- Disconnected states typically require adding tracks to create indirect connectivity

Current observations and environment feedback always override this skill.