# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the correct edit.

## Possible Strategies
1. **Analyze Current Tracks**: Check if CD is present or absent. If absent, determine if C and D are indirectly connected via other stations.
2. **Classify Relationship**: Determine if the relationship is direct, indirect, or disconnected.
3. **Apply Edit**: Based on the relationship, apply the edit (add/remove track) for K2.

## Retrieved Lessons
- **K2 (CD)**: If the pair is **direct** (track exists), remove CD. If **disconnected** (track absent), add CD. If **indirect** (connected via other stations), no action is taken.
- **Relationship Classification**: Direct (track exists), indirect (no direct track but connected via other stations), disconnected (no route connects the stations).

## Execution Checklist
1. **Check Current Tracks**: The current tracks include AB, AC, AD, AE, BC, BD, CE, DE. CD is not present.
2. **Determine Relationship**: C and D are connected via A (C-A-D), B (C-B-D), or E (C-E-D). Thus, the relationship is **indirect**.
3. **Apply Edit**: Since the relationship is indirect, the edit for K2 is to **do nothing** (no track is added or removed).

## Cautions
- Ensure the pre-press relationship is correctly classified (direct/indirect/disconnected) before applying the edit.
- Cross-verify with retrieved skills for consistency. If the relationship is indirect, the edit may have no effect.
- The same button and relationship always select the same edit, so follow the rules strictly based on the pre-press state.