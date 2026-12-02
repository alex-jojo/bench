# Track State Toggle After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K3 (BE) and classify the relationship between stations B and E before and after the toggle.

## Possible Strategies
1. Classify the current state of BE (direct/indirect/disconnected) before the press.  
2. Toggle the track between B and E (remove if present, add if absent).  
3. Verify the new state of BE and update the track map accordingly.  

## Retrieved Lessons
- **BE is classified as indirect** before the press because there is no direct track (BE) but a path via A-C-E.  
- **K3 (BE) toggles the track between B and E**, but the button's effect may depend on the current state (e.g., removing CE in some steps).  
- **Consistency rule**: The same button and relationship always select the same edit (add/remove), though anomalies may exist.  

## Execution Checklist
1. **Classify BE before the press**:  
   - Check if BE is present (yes) → classify as **indirect** (no direct track, but connected via A-C-E).  
2. **Toggle BE track**:  
   - Remove BE (since it is present).  
3. **Verify new state**:  
   - Confirm BE is removed from the track map.  
   - Check connectivity between B and E: no direct track, no indirect path (A-C-E is still present).  
   - Classify BE as **disconnected** after the toggle.  

## Cautions
- The button press for K3 may sometimes affect unrelated tracks (e.g., CE) in inconsistent states.  
- Always verify the final track map against the goal configuration.  
- If the button's effect deviates from the inspection pair, re-evaluate the toggle logic.  

Current observations and environment feedback always override this skill.