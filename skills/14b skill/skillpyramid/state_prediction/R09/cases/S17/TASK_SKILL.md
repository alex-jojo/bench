# Button Press Track Modification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) of the assigned inspection pair.

## Possible Strategies
1. Evaluate the pre-press relationship of the inspection pair (direct/indirect/disconnected)
2. Apply the rule: 
   - If direct → Remove the inspection pair's track
   - If indirect/disconnected → Add a track that connects the pair indirectly
3. Update the track map accordingly while preserving all other tracks

## Retrieved Lessons
- From **state-prediction-r09-h10**: When inspection pair is direct, the button removes the track (e.g., K2 removed CD when CD was direct). When disconnected, the button adds an indirect connection (e.g., K2 added BD to connect C-D via B).
- From **state-prediction-r09-h05**: K1 removes AB when direct, adds AB when disconnected. K2 adds tracks connected to C/D when disconnected.
- From **state-prediction-r09-h14**: K1 removes AE (connected to A) when AB was disconnected, adds DE (connected to A) when AB was direct.

## Execution Checklist
1. **Classify inspection pair relationship**:
   - Direct: Track exists between stations (e.g., AB is present)
   - Indirect: No direct track but connected via other stations
   - Disconnected: No route exists between stations

2. **Determine edit operation**:
   - If **direct**: Remove the inspection pair's track (e.g., AB)
   - If **indirect/disconnected**: Add a track that connects the pair indirectly (e.g., BD for C-D)

3. **Apply edit**:
   - For K1 (AB): 
     - If AB is direct → Remove AB
     - If AB is indirect/disconnected → Add AB (if disconnected) or modify indirect path (if indirect)
   - For K2 (CD): 
     - If CD is direct → Remove CD
     - If CD is indirect/disconnected → Add BD or AC to create indirect connection
   - For K3 (BE): 
     - If BE is direct → Remove BE
     - If BE is indirect/disconnected → Add BE (if disconnected) or modify indirect path (if indirect)

4. **Preserve all other tracks** not involved in the edit

## Cautions
- Some button actions may target unrelated tracks when the inspection pair is connected (e.g., K3 removed BC when BE was direct in H10-step6)
- The exact track to modify when multiple options exist is not always clear and may depend on environment-specific rules
- Always verify the pre-press relationship before applying the edit

Current observations and environment feedback always override this skill.