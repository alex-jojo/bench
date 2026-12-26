# Button-Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB)
2. Determine the pre-press relationship state of the inspection pair (direct/indirect/disconnected)
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K2 removes CD when direct)
   - **Indirect**: Remove a track in the indirect path (e.g., K2 removes AD when CD is indirect)
   - **Disconnected**: Add a track to create an indirect connection (e.g., K2 adds BE when CD is disconnected)

## Retrieved Lessons
- The "button-effect-relationship-map" skill provides a foundation for mapping button actions to track edits based on pre-press relationships. It specifies that for K1, when the inspection pair (AB) is in an indirect state, the action is to remove a track from the indirect path between A and B.

## Execution Checklist
1. **Analyze current tracks for inspection pair relationship**:
   - Current tracks: AC, AD, AE, BC, BD, CD, DE
   - Inspection pair: AB
   - Relationship: Indirect (A-B connected via A-C-B or A-D-B)
2. **Determine edit operation from rule table**:
   - For K1 with indirect relationship, remove a track from the indirect path (e.g., AD)
3. **Apply edit to track map**:
   - Remove AD from the track list
4. **Output resulting configuration**:
   - New tracks: AC, AE, BC, BD, CD, DE

## Cautions
- Exact track targets may vary based on context (e.g., K1 adds CE or AC depending on state)
- Rules for indirect relationships may involve removing tracks not directly in the inspection pair
- Disconnected states typically require adding tracks to create indirect connectivity

Current observations and environment feedback always override this skill.