# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) by evaluating the pre-press relationship between the inspection pair stations and toggling their direct connection.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (direct/indirect/disconnected)
2. Toggle the track between the inspection pair based on the relationship:
   - Direct: Remove the track
   - Indirect/Disconnected: Add the track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- The `track-toggle-inspection-pair` skill provides the core logic for toggling tracks based on pre-press relationships
- In trajectory H03, secondary modifications like removing BD when K2 is pressed and CD is disconnected were observed, but these do not apply to indirect connections
- The relationship classification (direct/indirect/disconnected) must be accurate to apply the correct toggle

## Execution Checklist
1. **Classify the inspection pair relationship**:
   - Check if a direct track exists between the pair
   - If no direct track, check if there's an indirect path through other stations
   - If no path exists, classify as disconnected

2. **Toggle the track**:
   - If direct: Remove the track between the pair
   - If indirect/disconnected: Add the track between the pair

3. **Maintain all other tracks**:
   - No changes are made to tracks not involving the inspection pair

## Cautions
- The same button may have different effects depending on the pre-press state
- Always verify the pre-press connectivity before applying the toggle
- Secondary modifications (like removing BD in some cases) are not part of the core toggle logic and may not apply here

Current observations and environment feedback always override this skill.