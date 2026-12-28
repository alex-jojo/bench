# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (inspection pair CD) by identifying the pre-press relationship of CD and applying the corresponding edit.

## Possible Strategies
1. **Identify the pre-press relationship** of the inspection pair CD. Since CD is already present in the initial track list, the relationship is **direct**.
2. **Apply the edit** for K2: remove a track connected to CD. Based on the rule, this is a track like AD (connected to D).
3. **Generate the updated track map** by removing the identified track from the initial list.

## Retrieved Lessons
- **Rule for K2 (CD):** If the inspection pair is **direct**, the edit is to **remove a track connected to CD** (e.g., AD).
- **Pre-press relationship for CD:** **Direct** (CD is present in the initial tracks).
- **Action:** Remove a track connected to CD (e.g., AD).

## Execution Checklist
1. **Check the initial track list** for the presence of CD. It is present, so the relationship is **direct**.
2. **Determine the track to remove** connected to CD. The track AD is connected to D (part of CD).
3. **Remove AD** from the initial tracks.
4. **List the remaining tracks** as the final track map.

## Cautions
- The same button and relationship always select the same edit. Ensure the action aligns with the pre-press relationship.
- The action may target non-CD tracks in certain states, but the rule aligns with CD when the relationship is direct.
- Current observations and environment feedback always override this skill.