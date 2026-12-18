# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: Confirm K2 is assigned to station pair CD.
2. **Check Track Presence**: Verify CD is absent from current tracks [AB, AD, AE, BC, BD, BE, CE, DE].
3. **Determine Pre-Press Relationship**: 
   - CD track is absent
   - Check alternative routes: C-B-D (BC and BD exist)
   - Classification: **Indirect** (no direct track, but connected via B)
4. **Apply Toggle Operation**: Add CD track (since it was absent)
5. **Predict Post-Press State**: 
   - CD is added
   - New direct connection between C and D

## Retrieved Lessons
- Always verify inspection pair assignment (K2 → CD)
- Prioritize track presence checks before classification
- Use existing connectivity paths for indirect relationship determination
- Toggle only the inspection pair's track (no cascading edits)

## Execution Checklist
- Confirm K2's assigned pair is CD
- Verify CD is not in current tracks
- Check alternative routes between C and D
- Add CD track (toggle operation)
- Update track map with CD
- Classify pre-press relationship as indirect

## Cautions
- Ensure no other tracks are modified (only CD is toggled)
- Revalidate connectivity if multiple buttons are pressed sequentially
- Handle edge cases where alternative routes might change after edits
Current observations and environment feedback always override this skill.