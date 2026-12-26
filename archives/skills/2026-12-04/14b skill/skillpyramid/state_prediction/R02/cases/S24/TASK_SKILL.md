# Predict Track Toggle for K3 (BE Pair)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
State prediction for a track map after a single K3 button press, focusing on the BE inspection pair.  

## Possible Strategies  
- Toggle the presence of the BE track based on its initial state.  
- Maintain all other tracks unchanged.  
- Classify the BE relationship as "direct" if BE exists before the press.  

## Retrieved Lessons  
- **state-prediction-r02-h03**: K3 toggles the BE track (add if absent, remove if present).  
- **state-prediction-r02-h13**: Confirmed K3 toggles BE in step 5 of H13.  
- **state-prediction-r02-h04**: K3 reliably toggles BE in steps 4–6 of H04.  

## Execution Checklist  
1. **Verify initial track configuration**: Confirm BE is present in the `before` state.  
2. **Toggle BE track**: Remove BE from the track list (since it is initially present).  
3. **Generate updated track list**: Exclude BE; retain all other tracks (AB, AC, AE, BC, BD, CD, CE, DE).  
4. **Classify BE relationship pre-press**: Label as "direct" due to the existing BE track.  

## Cautions  
- Some trajectories (e.g., H12, H17) show K3 modifying unrelated tracks (e.g., DE), but these are likely data inconsistencies or untested edge cases.  
- Ensure no other tracks are altered; only BE should be toggled.  
- If BE is absent initially, add it instead.  

Current observations and environment feedback always override this skill.