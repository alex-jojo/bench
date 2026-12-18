# Button Track Toggle and Relationship Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classifies the pre-press relationship between inspection pair stations and toggles the corresponding track based on its presence.

## Possible Strategies
1. **Identify Inspection Pair**: K2 is assigned to station pair CD.  
2. **Check Track Presence**:  
   - Current tracks: AC, AE, BC, BD, BE, CE, DE.  
   - CD is **not** present.  
3. **Determine Pre-Press Relationship**:  
   - No direct track (CD absent).  
   - Indirect routes exist via B (C-B-D) or E (C-E-D).  
   - **Classification**: *indirect*.  
4. **Apply Toggle Rule**:  
   - Add CD track (since it is absent).  
5. **Predict Post-Press State**:  
   - CD is added, creating a direct connection between C and D.  

## Retrieved Lessons
- **button-track-toggle-classification** ensures toggles only affect the inspection pair's track (CD here).  
- Relationships are classified strictly based on the inspection pair's track state, not other tracks.  

## Execution Checklist
- **Verify Inspection Pair**: Confirm K2 maps to CD.  
- **Track Presence Check**: Confirm CD is absent from current tracks.  
- **Indirect Route Validation**: Confirm alternative paths (e.g., C-B-D) exist.  
- **Toggle Operation**: Add CD track (no other edits allowed).  

## Cautions
- **No Unintended Edits**: Ensure only CD is modified; other tracks (e.g., AC, AE) remain unchanged.  
- **Pre-Press Classification**: Focus on state *before* the button press (CD absent, indirect).  
- **Post-Press State**: After adding CD, the relationship becomes *direct*, but this is irrelevant to the task's requirement to classify the pre-press state.  

Current observations and environment feedback always override this skill.