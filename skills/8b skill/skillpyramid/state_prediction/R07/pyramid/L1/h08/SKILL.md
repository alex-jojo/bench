---
name: state-prediction-r07-h08
description: |
  Classifies the relationship between inspection pair stations after a track toggle
---

# Track Relationship Classification after Toggle

## Purpose  
Classifies the relationship (direct, indirect, disconnected) between inspection pair stations after applying the track toggle.

## When to Use  
When analyzing the map state after a button press that toggles the inspection pair's track.

## Inputs / Expected Context  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Current map state (track presence/absence)  

## Workflow  
1. Identify the inspection pair (e.g., "AB" for K1).  
2. Check if the track between the two stations in the inspection pair exists in the current map.  
3. [reuse skill: toggle-inspection-pair-track | when: inspection pair known | provides: track toggle]  
4. After the toggle, determine the relationship:  
   - **Direct:** The inspection pair has a direct track (e.g., `BE` is present).  
   - **Indirect:** The inspection pair is connected via other tracks (e.g., `BE` is absent, but `BD` and `DE` exist).  
   - **Disconnected:** No path exists between the inspection pair (e.g., `BE` is absent, and no indirect routes exist).  

## Verification  
- Confirm the relationship classification matches the updated map state.  
- Ensure no other tracks are modified outside the inspection pair.  

## Constraints / Guardrails  
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.  

## Output  
The classified relationship (direct, indirect, disconnected) between the inspection pair stations after the toggle.
