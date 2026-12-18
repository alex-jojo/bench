# Button Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by determining the inspection pair's relationship state and applying the toggle operation.

## Possible Strategies
1. Identify the inspection pair for the button (K1 → AB)
2. Check if the track between the pair (AB) exists in the current tracks
3. Classify the relationship (direct/indirect/disconnected) based on track existence and connectivity
4. Apply the toggle operation (add/remove the track)
5. Update the track map accordingly

## Retrieved Lessons
- **K1 (AB)** toggles the direct track between A and B. If AB exists, pressing K1 removes it; if absent, it adds it.
- Relationship classification depends on track existence: direct (track exists), indirect (connected via other tracks), or disconnected (no route exists).
- The inspection pair directly determines the track being toggled, per the problem's explicit rules.

## Execution Checklist
- **Verify current tracks**: Confirm AB is present in the initial state.
- **Classify relationship**: Since AB exists, the pre-press relationship is **direct**.
- **Apply toggle operation**: Remove AB from the track map.
- **Update track list**: The new tracks will be AD, AE, BC, BD, BE, CE.

## Cautions
- Assumes the toggle operation strictly affects the inspection pair's track.
- Requires accurate initial track state verification.
- The relationship classification is based solely on the inspection pair's track existence, not indirect connections.

Current observations and environment feedback always override this skill.