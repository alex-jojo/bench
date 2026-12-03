# Track State Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration and station relationships after a single button press by toggling the inspection_pair track and evaluating connectivity.

## Possible Strategies
1. Verify initial track presence of inspection pair (BE)
2. Apply K3 button's toggle effect (remove BE track)
3. Analyze post-toggling connectivity between B and E using track-relationship-checker

## Retrieved Lessons
- **state-prediction-r12-h16**: Use track-relationship-checker for classification
- **state-prediction-r12-h12**: Button toggles direct connections
- **state-prediction-r12-h09**: Button effects require track presence analysis

## Execution Checklist
1. **Initial Track Check**: Confirm BE is present in current tracks
2. **Track Toggle**: Remove BE track as K3 press effect
3. **Connectivity Analysis**: 
   - Check if B and E are directly connected (no, BE is removed)
   - Verify indirect connections through other tracks:
     - B → A → E (AB and AE present)
     - B → D → E (BD and DE present)
4. **Classification Decision**: Determine relationship as indirect

## Cautions
- Button effect depends on current track state (BE is present, so removal creates indirect connection)
- Track removal may create disconnected states if no alternative routes exist
- Multiple routes can affect indirect connections (two paths exist here)

Current observations and environment feedback always override this skill.