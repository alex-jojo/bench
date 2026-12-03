# Classify BE Relationship Before Track Toggle

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations B and E as direct, indirect, or disconnected **before** pressing K3, based on the current track configuration.

## Possible Strategies
1. **Analyze current track state**: Check if the BE track exists directly or if B and E are connected via indirect paths.
2. **Apply K3 toggle logic**: Determine how the BE track's presence/absence affects connectivity.
3. **Classify based on connectivity rules**: Use direct/indirect/disconnected criteria from the track-relationship-classification skill.

## Retrieved Lessons
- **BE Connectivity Rule (state-prediction-r11-h15)**: 
  - If BE is indirect (no direct track but connected via other stations), pressing K3 adds the BE track (making it direct).
  - If BE is direct, pressing K3 removes it (making it disconnected).
  - If BE is disconnected, pressing K3 adds it (making it direct).
- **Track Relationship Framework (track-relationship-classification)**: 
  - **Direct**: Track exists.
  - **Indirect**: Track doesn't exist but stations are connected via other tracks.
  - **Disconnected**: No route exists between stations.

## Execution Checklist
- **Current Tracks**: AC, AD, AE, BD, CE, DE.
- **BE Track Presence**: Not explicitly listed → **absent**.
- **Path Analysis**:
  - B → D (BD exists).
  - D → E (DE exists).
  - **Indirect path exists** (B-D-E).
- **Classification Before Press**: 
  - No direct BE track.
  - Indirect path exists via D.
  - **Result**: `indirect`.

## Cautions
- Assumes the same button-to-track mapping (K3 ↔ BE) as defined in `inspection_pairs`.
- Requires accurate initial track state (no unintended modifications).
- Does not account for unobserved track changes or data inconsistencies.

Current observations and environment feedback always override this skill.