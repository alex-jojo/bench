# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track maps after a single button press, focusing on the inspection pair assigned to the button.

## Possible Strategies
1. Determine the initial relationship state (direct, indirect, disconnected) between the inspection pair
2. Apply toggle logic: remove track if direct, add track if disconnected, and follow consistent rules for indirect states
3. Maintain all other tracks unchanged while applying the button's effect

## Retrieved Lessons
- From state-prediction-r10-h19: When the inspection pair is directly connected, pressing the button removes the track. When disconnected, it adds a track connecting one station in the pair to another (though exact track selection is not deterministic).
- From state-prediction-r10-h17: The most consistent rule is toggling the track between the assigned pair, though some examples show unrelated track modifications that may indicate errors.
- From state-prediction-r10-h12: Button presses toggle the track between the assigned pair's stations, with some data inconsistencies suggesting possible errors in observed outcomes.

## Execution Checklist
1. **Classify the initial relationship** between the inspection pair (CD for K2):
   - Direct: Track CD is present
   - Indirect: No direct track but a path exists (e.g., C-B-D)
   - Disconnected: No path exists between C and D

2. **Apply the button's effect** based on the relationship:
   - **Direct**: Remove CD track
   - **Disconnected**: Add a track connecting one station in the pair to another (exact track not determined by pair alone)
   - **Indirect**: Based on inconsistent data, assume the button may add CD to make the connection direct (as in h19's Step 3 where K2 added BC when disconnected, but this case is indirect)

3. **Preserve all other tracks** unchanged (AB, AC, BC, BD, CE, DE remain)

4. **Verify the new relationship**:
   - If CD was added, the relationship becomes direct
   - If CD was removed, the relationship becomes indirect (via B) or disconnected (if B is removed)

## Cautions
- Same button may have different effects in different initial states (e.g., K2 added BC in one disconnected case and removed DE in another)
- Inconsistent data in retrieved skills suggests potential errors in observed outcomes, especially for indirect states
- When the relationship is indirect, the exact track added is not determined by the pair alone, requiring additional rules or data for accuracy

Current observations and environment feedback always override this skill.