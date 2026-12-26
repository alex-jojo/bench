# Track Map Prediction for K3 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one press of button K3 (inspection pair BE) given the current track configuration.

## Possible Strategies
1. Classify the pre-press relationship between B and E (direct/indirect/disconnected)
2. Apply the rule from retrieved skills: when inspection pair is direct, K3 removes the direct track BE
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h19: When inspection pair is directly connected, button removes the track (observed in step 3 for K3)
- From state-prediction-r05-h05: K3 follows toggle pattern (add if disconnected, remove if direct)
- From state-prediction-r05-h10: Direct BE relationship triggers removal of BE track

## Execution Checklist
1. Verify current tracks contain BE (direct connection)
2. Confirm K3's rule for direct relationships: remove BE track
3. Generate new track list by removing BE from the original set

## Cautions
- Inconsistent cases exist where K3 modified non-inspection-pair tracks when BE was direct (e.g., removing BD instead of BE)
- Always verify the relationship classification before applying the rule
- Consider that indirect cases may require different handling

Current observations and environment feedback always override this skill.