# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by analyzing the pre-press relationship of the inspection pair and applying the button's edit rule.

## Possible Strategies
1. **Classify the pre-press relationship** of the inspection pair (CD) based on the initial track list.
2. **Determine the button's edit** (add or remove CD) based on the relationship classification.
3. **Apply the edit** to the initial track list to generate the post-press track map.

## Retrieved Lessons
- **K2 (CD) edit rule**: If the inspection pair is **disconnected**, remove the track; if **direct**, remove the track (as per consistent button-relationship mapping).
- **Pre-press relationship classification**: Direct if the track exists; indirect if connected via other stations; disconnected if no route exists.
- **Consistency check**: The same button and relationship always select the same edit, regardless of the current state.

## Execution Checklist
1. **Check initial tracks**: Confirm CD is present in the before state.
2. **Classify CD relationship**: Since CD is present, the relationship is **direct**.
3. **Apply K2 edit**: Remove CD (as per the rule for direct pairs).
4. **Generate post-press tracks**: Remove CD from the initial list.

## Cautions
- Ensure the pre-press relationship is determined based on the **initial track list**, not the post-press state.
- Verify that the button's edit aligns with the inspection pair's status (direct/indirect/disconnected).
- If the button's effect deviates from the inspection pair (e.g., adding unrelated tracks), re-evaluate the relationship classification.

Current observations and environment feedback always override this skill.