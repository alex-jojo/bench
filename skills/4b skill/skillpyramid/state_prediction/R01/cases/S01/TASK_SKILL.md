# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2, considering the pre-press relationship of the inspection pair CD and applying the corresponding track modification.

## Possible Strategies
1. **Analyze the pre-press relationship** of the inspection pair CD to determine whether it is direct, indirect, or disconnected.
2. **Apply the edit** based on the retrieved skill's instruction: if the pair is disconnected, add a track to connect them (e.g., BC for CD).
3. **Update the track map** by removing or adding the specified track, ensuring all other tracks remain unchanged.

## Retrieved Lessons
- **K2 (CD)** is classified as **disconnected** before the press, triggering the addition of a track (BC) to connect C and D through B.
- Pressing K2 **removes** the direct track CD if it exists and **adds** a new track BC to establish connectivity.

## Execution Checklist
- **Check the current tracks**: CD is present in the initial state.
- **Classify the relationship**: CD is directly connected (track exists), but the retrieved skill indicates it is disconnected. This discrepancy suggests a potential error in the skill's logic.
- **Apply the edit**: Remove CD (as per the skill's instruction) and add BC to connect C and D via B.
- **Verify the final track map**: Ensure all tracks are updated correctly, with CD removed and BC added.

## Cautions
- The retrieved skill may have conflicting information (e.g., CD is present but classified as disconnected). Always prioritize the current observation and environment feedback.
- The edit for K2 consistently adds BC when the pair is disconnected, even if CD is already present. This may require removing CD and adding BC to achieve the desired connectivity.
- Ensure no other tracks are modified unless explicitly instructed by the skill.

Current observations and environment feedback always override this skill.