# Predict Track Map After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) based on the pre-press relationship of the inspection pair and the button's edit rule.

## Possible Strategies
1. Classify the pre-press relationship of BE (direct, indirect, or disconnected).
2. Apply the button's edit (add/remove) based on the relationship and the rule table.

## Retrieved Lessons
- **K3 (BE) Edit Rule**: If the pre-press relationship is **disconnected**, add BE. If **direct**, remove BE (as per the rule that the same button and relationship always select the same edit).
- **Current Tracks**: BE is present in the initial state, indicating a **direct** relationship.
- **Consistency Check**: The button's effect depends on the current state, but the rule table must be followed strictly for the same button and relationship.

## Execution Checklist
1. **Classify BE's pre-press relationship**:
   - Check if BE is directly connected (track exists) → **Direct**.
2. **Apply K3's edit**:
   - Since BE is direct, the edit is to **remove BE**.
3. **Update the track map**:
   - Remove BE from the initial tracks.

## Cautions
- Button effects may vary based on the current map state, but the rule table must be followed strictly for the same button and relationship.
- Verify that the edit targets the correct track (BE) and not unrelated tracks.
- Current observations and environment feedback always override this skill.