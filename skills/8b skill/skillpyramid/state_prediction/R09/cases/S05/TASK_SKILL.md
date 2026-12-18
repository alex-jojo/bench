# Track Map Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing a button by analyzing the inspection pair relationship and applying the button's edit rule.

## Possible Strategies
1. Identify the inspection pair for the button (K3 → BE)
2. Determine the pre-press relationship between BE (direct/indirect/disconnected)
3. Apply the button's edit rule to the track map

## Retrieved Lessons
- **K3 (BE) Edit Rule**: Pressing K3 toggles the BE track. If BE is absent (disconnected or indirect), it is added (direct). If present, it is removed (disconnected).
- **Pre-Press Relationship Analysis**: For BE, check if a direct track exists. If not, determine if an indirect path exists through other stations.
- **Track Map Update**: After applying the edit, update the track map by adding/removing the specified track while keeping other tracks unchanged.

## Execution Checklist
- **Identify Inspection Pair**: Confirm K3 corresponds to BE.
- **Check Current Tracks**: Verify the initial tracks include AB, AC, AD, AE, BC, CE, DE.
- **Determine Pre-Press Relationship**: 
  - **Direct**: BE track exists (no in current tracks).
  - **Indirect**: B and E are connected via A (B-A-E) or C (B-C-E).
  - **Disconnected**: Not applicable, as indirect paths exist.
- **Apply Edit Rule**: Since BE is absent and relationship is indirect, pressing K3 adds BE track.
- **Update Track Map**: Add BE to the existing tracks, resulting in AB, AC, AD, AE, BC, CE, DE, BE.

## Cautions
- The same button may have different effects based on the current track state; pre-press relationship analysis is critical.
- Ensure no other tracks are modified except the target track specified by the button's inspection pair.

Current observations and environment feedback always override this skill.