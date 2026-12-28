# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) based on the pre-press relationship of the inspection pair and the button's edit rule.

## Possible Strategies
1. **Classify the pre-press relationship of CD**: Determine if CD is direct, indirect, or disconnected.
2. **Apply the button-specific edit**: Remove CD if it is direct, or add a connecting track if it is disconnected.
3. **Generate the updated track map**: Adjust the initial tracks according to the edit.

## Retrieved Lessons
- **Rule for K2 (CD)**: If the inspection pair (CD) is **direct** (track exists), pressing K2 removes the track. If **disconnected**, it adds a connecting track (e.g., BC).
- **Initial Tracks**: AB, AC, AD, BD, BE, CD, CE.
- **Pre-Press Relationship**: CD is **direct** (present in initial tracks).

## Execution Checklist
- **Classify CD**: CD is present in initial tracks → **direct** relationship.
- **Apply Edit**: Pressing K2 removes CD.
- **Update Tracks**: Remove CD from the initial list.

## Cautions
- The same button and relationship always trigger the same edit. Verify that the retrieved skill's logic aligns with the current track configuration.
- The edit for K2 (CD) is to remove the direct track when it is present, as per the rule.
- Current observations and environment feedback always override this skill.