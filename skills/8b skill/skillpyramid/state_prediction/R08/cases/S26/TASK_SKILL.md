# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. **Verify current track presence** for the inspection pair (AB for K1).  
   - The current tracks include AB, so the direct track exists.  
2. **Check for indirect connectivity** through other stations:  
   - A is connected to C, D, E; B is connected to C, D.  
   - A and B are already directly connected via AB, so indirect paths are irrelevant for classification.  
3. **Apply toggle rule**: Pressing K1 will remove AB, but classification is based on pre-press state.  

## Retrieved Lessons
- **track-toggle-classification**: Use track presence/absence and connectivity rules to determine relationship categories.  
  - Direct: Track exists (AB is present).  
  - Indirect: No direct track but connected via other tracks (not applicable here).  
  - Disconnected: No track or indirect path exists (not applicable here).  

## Execution Checklist
- **Current track state**: AB is present.  
- **Classification**: Direct (track exists between A and B).  
- **Toggle effect**: Pressing K1 will remove AB, but pre-press classification remains direct.  

## Cautions
- The classification is based solely on the pre-press state, not post-press outcomes.  
- Ensure the inspection pair's track is explicitly checked for presence/absence.  
- Indirect paths are irrelevant if a direct track exists.  

Current observations and environment feedback always override this skill.