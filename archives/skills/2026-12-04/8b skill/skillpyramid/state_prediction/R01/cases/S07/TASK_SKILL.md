# Button Press Track Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track relationships after pressing a button by analyzing inspection pairs and current track state, focusing on classification before the press.

## Possible Strategies
1. Identify the inspection pair assigned to the button (K3 → BE).
2. Check if the track for the inspection pair (BE) exists in the current state.
3. Evaluate connectivity between the stations using existing tracks to classify as direct, indirect, or disconnected.

## Retrieved Lessons
- **K3 (BE) Toggle**: Pressing K3 toggles the BE track. The current tracks do not include BE, so pressing K3 will add it.
- **Connectivity Analysis**: Before the press, check if B and E are directly connected (BE track present) or connected via other tracks (indirect). If no path exists, classify as disconnected.

## Execution Checklist
- **Current Tracks**: AC, AD, AE, BD, CE, DE.
- **Inspection Pair**: K3 → BE.
- **Track Existence**: BE is not present in the current tracks.
- **Connectivity Check**: 
  - B is connected to D (BD).
  - D is connected to E (DE).
  - B is also connected to A (AD), and A is connected to E (AE), creating an alternative path (B-A-E).
- **Classification**: Stations B and E are indirectly connected through multiple paths (B-D-E or B-A-E).

## Cautions
- Assumes the button press toggles the track for the inspection pair (BE).
- Does not account for indirect paths unless explicitly tracked.
- Requires accurate initial track observation to ensure correct classification.

Current observations and environment feedback always override this skill.