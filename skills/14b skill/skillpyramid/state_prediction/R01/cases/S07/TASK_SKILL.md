# Track Toggle Predictor for K3 (BE Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K3 (BE inspection pair) by applying relationship-based toggle rules

## Possible Strategies
1. Analyze current connectivity between B and E
2. Classify relationship as direct/indirect/disconnected
3. Apply K3's rule for that relationship state
4. Update track map with resulting edit

## Retrieved Lessons
- From state-prediction-r01-h16: K3 removes BE track if direct, toggles via shared logic for disconnected, and delegates indirect path modification
- From state-prediction-r01-h07: For indirect BE relationships, K3 removes DE track (as seen in H07 step 4)
- From state-prediction-r01-h08: Indirect BE connections via D-E trigger removal of DE track

## Execution Checklist
1. Check current tracks: AC, AD, AE, BD, CE, DE
2. Determine BE relationship:
   - No direct BE track
   - Path exists: B-D-E (via BD and DE)
   - Classification: Indirect
3. Apply rule for K3 + indirect BE:
   - Remove track DE (as per H07 and H08 patterns)
4. Resulting tracks: AC, AD, AE, BD, CE

## Cautions
- Relationship classification depends on full connectivity, not just direct tracks
- Rule table not provided - using observed patterns from H07/H08
- Indirect path modification rules are button-specific (K3 removes DE for BE indirect)

Current observations and environment feedback always override this skill.