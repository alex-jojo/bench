# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after a button press and classify the connectivity of an inspection pair based on the pre-press state.

## Possible Strategies
1. Map the button to its assigned station pair (K3 → BE).
2. Check the current presence of the BE track in the map.
3. Simulate the toggle operation (remove BE since it exists).
4. Classify connectivity of BE pair pre-press using existing tracks.

## Retrieved Lessons
- **Toggling Logic**: K3 toggles the BE track. Since BE is already present, it will be removed.
- **Connectivity Classification**: Pre-press state determines classification. With BE present, the pair is "direct".

## Execution Checklist
- **Verify Initial Tracks**: Confirm BE is in the current track list.
- **Simulate Toggle**: Remove BE from the track map.
- **Classify Pre-Press State**: BE has a direct track (BE exists), so classification is "direct".

## Cautions
- Classification is strictly based on pre-press state, not post-press outcomes.
- Only the BE track is modified; all other tracks (AB, AD, AE, BC, BD, CD) remain unchanged.
- Ensure no other paths affect the classification of BE before the press.

Current observations and environment feedback always override this skill.