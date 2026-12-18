# Button Track Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict track map changes after a button press by analyzing inspection pairs and current track states.

## Possible Strategies
1. Identify the inspection pair (BE) and its pre-press relationship
2. Determine the button's track toggle operation (add/remove)
3. Apply the edit to current tracks
4. Predict resulting track map and connectivity

## Retrieved Lessons
- **K3 (BE) Button Rule:** When BE is present (direct relationship), pressing K3 removes the BE track (confirmed by multiple skills including state-prediction-r12-h12 and state-prediction-r12-h09).
- **Track Toggle Mechanism:** Buttons toggle specific tracks based on inspection pairs (K3 toggles BE).
- **State Dependency:** Button effects depend on current track state (present/absent).

## Execution Checklist
1. **Verify Current Tracks:** Confirm BE is present in initial observation.
2. **Determine Relationship:** Since BE exists, the pre-press relationship is **direct**.
3. **Apply Button Effect:** Pressing K3 removes BE track.
4. **Update Track Map:** Remove BE from current tracks.

## Cautions
- Button effects depend on current track state; assume BE is present.
- Only the targeted track (BE) changes; all other tracks remain unchanged.
- Verify pre-press connectivity before applying edits.

Current observations and environment feedback always override this skill.