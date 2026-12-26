# Predict Track Toggle After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration after pressing a button assigned to a station pair (K2: CD).

## Possible Strategies
1. Determine the relationship (direct/indirect/disconnected) between the inspection pair (CD) before pressing the button.
2. Apply the toggle rule: if the pair's track is present, remove it; if absent, add it. 
3. Verify against retrieved skills that show consistent behavior for direct/indirect/disconnected states.

## Retrieved Lessons
- **state-prediction-r10-h12**: Confirms K2 toggles CD when directly applicable (e.g., CD present → removed, CD absent → added).
- **state-prediction-r10-h19**: Suggests that when the pair is disconnected, the button may add a track connecting one pair station to another (e.g., BC when CD is disconnected). However, this conflicts with other skills.
- **state-prediction-r10-h04**: Supports the toggle rule for CD when directly applicable (e.g., CD removed when present, added when absent).

## Execution Checklist
1. **Classify the relationship** between C and D before pressing K2:
   - **Direct**: CD track exists in the current map.
   - **Indirect**: C and D are connected through other stations (e.g., C-B-D or C-E-D).
   - **Disconnected**: No path exists between C and D.
   
2. **Apply the toggle rule**:
   - If CD is **present** (direct), remove it.
   - If CD is **absent** (indirect or disconnected), add it.
   - **Note**: Conflicting examples in retrieved skills suggest that when disconnected, the button may add unrelated tracks (e.g., BC). However, the problem statement specifies that the same button and relationship always select the same edit, so we prioritize the toggle rule for consistency.

3. **Generate the new track list**:
   - **Current tracks**: AB, AD, AE, BC, BD, BE, CE, DE.
   - **CD is absent** (no CD track), but C and D are connected via B (BC, BD) and E (CE, DE). Thus, the relationship is **indirect**.
   - **Action**: Add CD to the track list.

4. **Verify**: Ensure all other tracks remain unchanged.

## Cautions
- Conflicting examples in retrieved skills (e.g., K2 adding BC instead of CD when disconnected) suggest potential inconsistencies in the environment. However, the problem statement emphasizes that the same button and relationship always select the same edit, so the toggle rule is prioritized here.
- Always verify the current relationship (direct/indirect/disconnected) before applying the toggle logic.

Current observations and environment feedback always override this skill.