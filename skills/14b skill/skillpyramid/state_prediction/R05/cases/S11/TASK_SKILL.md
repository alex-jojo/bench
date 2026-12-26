# Track Prediction After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one K1 button press based on the pre-press relationship between stations A and B.

## Possible Strategies
1. Classify the pre-press relationship between A and B as direct, indirect, or disconnected
2. Apply the rule for K1+relationship pair from retrieved skills:
   - If indirect, remove a track connected to A (e.g., AC)
   - If disconnected, add track AB
   - If direct, remove track AB (inconsistent evidence)

## Retrieved Lessons
- From state-prediction-r05-h19: Button actions depend on inspection pair relationship, with indirect cases showing inconsistent effects
- From state-prediction-r05-h10: K1 removes a track connected to A when AB is indirect (e.g., removed AC in H10-step3)
- From state-prediction-r05-h18: K1 removes a track connected to A when AB is indirectly connected (e.g., removed AC when connected via C)

## Execution Checklist
1. Analyze current tracks: AC, AD, BC, BD, CD, CE, DE
2. Determine AB relationship:
   - A connected to C and D
   - B connected to C and D
   - Path A-C-B and A-D-B exist → indirect relationship
3. Apply rule for K1+indirect: Remove a track connected to A (AC or AD)
   - Based on H10-step3 and H18 examples, remove AC
4. Update track list by removing AC

## Cautions
- Rules[action][relationship] mapping is not explicitly provided
- Same button/relationship pair may have different effects in different initial states
- Must distinguish between direct/indirect relationships accurately
- Inconsistent evidence for direct relationship cases (e.g., H19-step6 added DE instead of removing AB)

Current observations and environment feedback always override this skill.