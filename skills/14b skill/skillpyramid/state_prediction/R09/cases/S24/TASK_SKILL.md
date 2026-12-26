# Predict Track Modification After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing a button (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) of the inspection pair assigned to that button.

## Possible Strategies
1. Identify the inspection pair for the button (K3 → BE)
2. Classify the pre-press relationship between the inspection pair's stations
3. Apply the rule: 
   - If direct → Remove a track connected to one of the inspection pair's stations
   - If indirect/disconnected → Add a track that connects the pair indirectly or add the direct track

## Retrieved Lessons
- From state-prediction-r09-h10: When inspection pair is direct (e.g., BE exists), pressing K3 removes a track connected to B or E (e.g., BC)
- From state-prediction-r09-h14: When BE is direct, K3 removes a track connected to B or E (e.g., BC)
- From state-prediction-r09-h05: When BE is direct, K3 removes a track connected to B (e.g., BC)

## Execution Checklist
1. **Identify inspection pair**: For K3, the pair is BE
2. **Check current tracks**: BE is present (direct connection)
3. **Determine relationship**: Direct (BE exists)
4. **Apply rule**: Remove a track connected to B or E
   - From historical examples, BC is typically removed when BE is direct
5. **Update track list**: Remove BC from the current tracks

## Cautions
- The exact track to remove may vary depending on the current map state, but historical data shows BC is commonly removed when BE is direct
- If no track connected to B or E exists (unlikely in this case), alternative rules may apply
- This skill assumes the rule table from historical trajectories applies to this instance

Current observations and environment feedback always override this skill.