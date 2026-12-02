# Predict Track Map After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the pair BE's relationship before the press, based on consistent button effects.

## Possible Strategies
1. **Confirm current tracks**: Check if BE is present in the initial track list.  
2. **Apply K3's effect**: Toggle the BE track (remove if present, add if absent).  
3. **Classify BE's state**: Determine if BE is direct, indirect, or disconnected before the press.  

## Retrieved Lessons
- **Button Consistency**: Pressing K3 (BE) toggles the direct track between B and E (e.g., adds BE if absent, removes BE if present).  
- **Track Classification**: BE is classified as **direct** if the track exists before the press.  
- **State-Dependent Effects**: The button's action depends on the current track state of the pair.  

## Execution Checklist
- **Current Tracks**: BE is present in the initial list (AB, AC, AE, BC, BD, BE, CD).  
- **K3 Effect**: Remove BE (toggle the track).  
- **Classify BE**: Direct (track exists before press).  
- **Final Tracks**: AB, AC, AE, BC, BD, CD (BE removed).  

## Cautions
- Button effects are consistent but depend on the current track state.  
- Verify BE's presence before applying K3.  
- The same button (K3) always toggles the track between B and E, not other tracks.  

Current observations and environment feedback always override this skill.