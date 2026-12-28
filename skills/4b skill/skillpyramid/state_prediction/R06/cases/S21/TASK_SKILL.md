# Predict Track Map After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the pre-press relationship of the inspection pair AB and applying the consistent edit rule.

## Possible Strategies
1. **Identify Pre-Press Relationship**: Determine if AB is direct, indirect, or disconnected based on current tracks.
2. **Apply Edit Rule**: Use the consistent edit (add/remove) for K1 based on the relationship.
3. **Generate Final Map**: Remove or add AB as per the rule and list the resulting tracks.

## Retrieved Lessons
- **K1 (AB)**: If the pair is disconnected, the button adds AB. If direct, it removes AB (based on consistent edit rule).
- **Relationship Analysis**: AB is directly connected by a track (AB is present), so the relationship is **direct**.
- **Consistent Edit**: The same button and relationship always trigger the same action (remove AB in this case).

## Execution Checklist
- **Check Current Tracks**: AB is present (direct relationship).
- **Apply Edit**: Remove AB as per the rule for direct pairs.
- **List Final Tracks**: Exclude AB from the initial tracks.

## Cautions
- Ensure the edit rule applies consistently to the inspection pair, even if the track is already present.
- Verify that the same button and relationship always trigger the same action.
- Current observations and environment feedback always override this skill.