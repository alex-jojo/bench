---
name: track-toggle-classification
description: |
  Determines track presence and classifies station relationships (direct/indirect/disconnected) before applying toggles
---

# Track Toggle Classification

## Purpose  
Classifies the relationship between two stations (direct, indirect, disconnected) based on track presence and applies toggle actions to add/remove tracks.

## When to Use  
- Before pressing a button to assess track state and classification.  
- When determining the effect of a button press on connectivity.  

## Inputs / Expected Context  
- Current map state (track presence/absence).  
- Inspection pair (e.g., "AB", "CD", "BE").  

## Workflow  
1. **Check Track Presence**: Verify if the track between the inspection pair exists in the current map.  
2. **Classify Relationship**:  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: Track does not exist, but stations are connected via other tracks.  
   - **Disconnected**: Track does not exist, and no indirect path exists.  
3. **Apply Toggle**:  
   - If track exists, remove it.  
   - If track does not exist, add it.  

## Verification  
- Confirm classification matches the map state before the toggle.  
- Validate the toggle action aligns with the track's presence/absence change.  

## Constraints / Guardrails  
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.  

## Output  
- Classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- Updated track state after the toggle.

[reuse skill: track-toggle-classification | when: classification needed | provides: track state and relationship classification]
