# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 by determining the pre-press relationship of the inspection pair CD and applying the rule for K2.

## Possible Strategies
1. Analyze the current track map to classify the relationship between stations C and D.
2. Apply the rule that the same button and relationship always select the same edit (add/remove a track).
3. Verify that the edit targets the correct track based on the inspection pair's relationship.

## Retrieved Lessons
- **Indirect Connection**: When stations are connected via other stations (e.g., C-B-D), their relationship is indirect. For K2 (CD), adding the direct track CD resolves this indirect connection.
- **Add Track for Indirect Pairs**: The rule states that for indirect relationships, the button edit is to add the direct track between the pair.
- **Consistent Rule Application**: The same button and relationship always select the same edit, regardless of other tracks.

## Execution Checklist
- **Step 1**: Check current tracks for direct connections between C and D. Since CD is not present, check for indirect paths (C-B-D). 
- **Step 2**: Classify CD's relationship as indirect (no direct track, but connected via B).
- **Step 3**: Apply the rule for K2 (CD) when the relationship is indirect: add the direct track CD.
- **Step 4**: Confirm the new track map includes all original tracks plus CD.

## Cautions
- Ensure the edit targets the correct track (CD) based on the inspection pair's relationship.
- Verify that the rule applies consistently across similar cases (e.g., BE being indirect leads to adding BE).
- Current observations and environment feedback always override this skill.