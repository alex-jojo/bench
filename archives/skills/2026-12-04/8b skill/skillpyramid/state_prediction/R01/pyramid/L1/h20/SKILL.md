---
name: state-prediction-r01-h20
description: |
  Skill: Button Press Toggles Track Presence
---

### Skill: Button Press Toggles Track Presence  
**Applicability**: When a button is pressed, it toggles the presence of the track between the two stations in its inspection pair.  

**Observations**:  
- **Step 1 (K2: CD)**: CD was present (direct), so pressing K2 removed it (disconnected).  
- **Step 2 (K3: BE)**: BE was present (direct), so pressing K3 removed it (disconnected).  
- **Step 3 (K1: AB)**: AB was absent (disconnected), so pressing K1 added it (direct).  
- **Step 4 (K3: BE)**: BE was absent (disconnected), so pressing K3 added it (direct).  
- **Step 5 (K1: AB)**: AB was absent (disconnected), so pressing K1 added it (direct).  
- **Step 6 (K2: CD)**: CD was absent (disconnected), so pressing K2 added it (direct).  
- **Step 7 (K2: CD)**: CD was absent (disconnected), so pressing K2 added it (direct).  

**Rules**:  
1. **Direct/Disconnected Classification**: Before pressing a button, the relationship between the inspection pair is:  
   - **Direct** if the track exists in the current map.  
   - **Disconnected** if the track does not exist.  
2. **Toggle Effect**: Pressing a button adds the track if absent, or removes it if present.  

**Unresolved Cases**:  
- **Indirect Connections**: The inspection pair's stations are never connected via other stations in this instance. The evidence only shows direct or disconnected states for the inspection pairs.  
- **Multiple Tracks**: The problem assumes no multiple tracks between the same stations.  

**Cited Trajectory**: H20 (steps 1–7).  
**Evidence**: All steps align with the toggle effect and classification rules. No contradictions observed.

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing track state | provides: classification and toggle]  
2. Apply the toggle action based on the classification result.  

## Verification
- Confirm the track's presence/absence matches the toggle action.  
- Validate the classification aligns with the map state before the press.  

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.  

## Output
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- The updated track state after the toggle.
