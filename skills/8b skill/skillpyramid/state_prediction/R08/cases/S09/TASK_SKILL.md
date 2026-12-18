# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: K3 is assigned to BE, so focus on stations B and E.
2. **Check Track Presence**: Verify if BE track exists in current state (it does not).
3. **Classify Pre-Press Relationship**: 
   - BE track is absent.
   - Check for indirect routes: 
     - B connected to D (BD) and D connected to E (DE) → B-D-E
     - B connected to C (BC) and C connected to E (CE) → B-C-E
   - Multiple indirect routes exist → **Indirect** relationship.
4. **Apply Toggle Rule**: 
   - BE track is absent → add it (direct connection).
5. **Update Map State**: 
   - Add BE track to existing tracks [AB, AD, BC, BD, CE, DE] → new map includes BE.

## Retrieved Lessons
- **button-track-toggle-classification** ensures only inspection pair tracks are toggled.
- Pre-press classification depends solely on inspection pair's track state and connectivity, not other tracks.

## Execution Checklist
- Confirm BE track is absent in current state.
- Verify indirect routes exist through other tracks (BD/DE or BC/CE).
- Toggle BE track (add it).
- Update track map to include BE.

## Cautions
- No unintended edits to non-inspection-pair tracks (e.g., AB or CD).
- Pre-press classification is strictly based on state before the toggle.
- Assumes K3 always toggles BE track as per problem constraints.

Current observations and environment feedback always override this skill.