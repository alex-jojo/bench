# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: For button K2, the inspection pair is CD.
2. **Check Track Presence**: 
   - The track CD is **not** present in the initial state (`before` tracks: AB, AC, BC, BD, CE, DE).
3. **Classify Pre-Press Relationship**: 
   - Since CD track is absent, check for indirect routes. 
   - C is connected to B (BC), and B is connected to D (BD), creating an indirect path via B. 
   - **Classification**: `indirect`.
4. **Apply Toggle Rule**: 
   - Add track CD (since it was absent).
5. **Predict Post-Press State**: 
   - Tracks after K2 press: AB, AC, BC, BD, CE, DE, **CD**.

## Retrieved Lessons
- The inspection pair CD is toggled by K2. 
- Pre-press relationship classification depends on track presence and alternative routes. 
- Toggling only affects the inspection pair's track (CD), preserving other tracks.

## Execution Checklist
- Confirm inspection pair for K2 is CD. 
- Verify CD track is absent in initial state. 
- Validate indirect route via BC and BD exists. 
- Apply toggle to add CD track. 
- Ensure no other tracks are modified.

## Cautions
- Ensure no unintended edits to non-CD tracks. 
- The classification depends on the exact initial track state. 
- If alternative routes change, re-evaluate connectivity.