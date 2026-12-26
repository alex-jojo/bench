# Track Toggle Based on Relationship State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify tracks between stations based on the pre-press relationship state (direct, indirect, disconnected) of the inspection pair using a shared toggle logic.

## Possible Strategies
1. Identify the inspection pair based on the button pressed (K1: AB, K2: CD, K3: BE).
2. Determine the pre-press relationship state of the inspection pair:
   - Direct: Track exists between the pair.
   - Indirect: No direct track, but connected via other stations.
   - Disconnected: No route exists between the pair.
3. Apply the toggle rule:
   - If **direct**: Remove the direct track between the pair.
   - If **disconnected**: Add the direct track between the pair.
   - If **indirect**: Add a track that reinforces the indirect path (e.g., AD for CD).

## Retrieved Lessons
- **state-prediction-r01-h19**: When K2 is pressed and CD is indirect, a track like AD is added to reinforce the indirect path.
- **state-prediction-r01-h01**: For K2 on indirect CD, adding a track (e.g., AD) is a consistent action.
- **state-prediction-r01-h11**: Button effects are determined by the inspection pair's relationship state, with indirect cases requiring track additions.

## Execution Checklist
1. **Identify inspection pair**: For K2, the pair is CD.
2. **Check current tracks**: AB, AC, BC, BD, CE, DE.
3. **Determine CD relationship**:
   - No direct track (CD not present).
   - Indirect connection via C-B-D and C-E-D.
4. **Apply toggle rule for indirect CD**: Add a track that reinforces the indirect path (e.g., AD).
5. **Update track map**: Add AD while preserving all other tracks.

## Cautions
- The same button and relationship always select the same edit, but the target track may vary based on the current map state.
- Always verify the pre-press relationship before applying the toggle rule.
- Indirect modifications may involve adding auxiliary tracks (e.g., AD) to support connectivity.

Current observations and environment feedback always override this skill.