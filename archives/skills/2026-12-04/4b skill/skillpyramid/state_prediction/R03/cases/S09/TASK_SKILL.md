# Predict Track State After Pressing K3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map state after pressing K3, considering the current tracks and the button's effect on the inspection pair BE.

## Possible Strategies
1. **Check Current Tracks**: Verify if the track between BE is present in the current map.
2. **Apply K3's Effect**: Toggle the presence of the BE track (add if absent, remove if present).
3. **Classify Relationship**: Determine the relationship (direct, indirect, disconnected) for BE before the press.

## Retrieved Lessons
- **Button Toggling**: Pressing K3 (BE) toggles the presence of the BE track. If BE is not present, it is added; if present, it is removed.
- **Relationship Classification**: 
  - **Direct**: A direct track exists between the two stations.
  - **Indirect**: Stations are connected via other stations.
  - **Disconnected**: No route connects the stations.

## Execution Checklist
1. **Check Current Tracks**: 
   - Current tracks: AB, AD, BC, BD, CE, DE. 
   - BE is **not** present in the current tracks.
2. **Apply K3's Effect**: 
   - Since BE is not present, pressing K3 **adds** the track BE.
3. **Classify BE Before Press**: 
   - B is connected to A, D, and C. E is connected to C and D. 
   - B → D → E forms an indirect path. 
   - **Classification**: Indirect (no direct track, but connected via D).

## Cautions
- **Button Dependency**: The button's effect depends on the current state of the track. If BE is present, pressing K3 removes it; if absent, it adds it.
- **Consistency**: The same button and relationship always select the same edit (BE track toggling).
- **Environmental Feedback**: Always override this skill with current observations if they contradict the framework.

Current observations and environment feedback always override this skill.