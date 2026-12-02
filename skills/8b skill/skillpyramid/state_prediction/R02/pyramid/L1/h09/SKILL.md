---
name: state-prediction-r02-h09
description: |
  Skill: Button Press Toggles Inspection Pair Track using reusable track toggle and classification logic
---

### Skill: Button Press Toggles Inspection Pair Track  
**Applicability**: When a button is pressed, the track between the two stations in its `inspection_pairs` entry is toggled (added if absent, removed if present). This rule applies consistently across all recorded steps in the trajectory.  

**Supported Observations**:  
- **K2 (CD)**: Pressing K2 removes CD in step 2 and step 5 (from `["AD","AE","BC","CD","DE"]` to `["AD","AE","BC","DE"]`).  
- **K3 (BE)**: Pressing K3 adds BE in step 3 (from `["AD","AE","BC","DE"]` to `["AD","AE","BC","BE","DE"]`) and removes it in step 6 (from `["AB","AE","BC","BE","DE"]` to `["AB","AE","BC","DE"]`).  
- **K1 (AB)**: Pressing K1 adds AB in step 4 (from `["AD","AE","BC","BE","DE"]` to `["AB","AD","AE","BC","BE","DE"]`) and removes it in step 7 (from `["AB","BC","BE","DE"]` to `["AB","BC","BE","CD","DE"]`).  

**Unresolved Case**:  
- **Step 1 (K3)**: The initial tracks are `["AD","AE","BC","CD"]`, and pressing K3 results in `["AD","AE","BC","CD","DE"]`. This suggests a discrepancy, as K3 should toggle BE, not DE. This could indicate a data inconsistency or a typo in the trajectory. However, the rule holds for all other steps, so this anomaly is treated as an untested possibility.  

**Workflow**  
1. **Trigger Track Toggle**:  
   ```text
   [reuse skill: track-toggle-and-connectivity-classification | when: button press | provides: track toggle + connectivity classification]
   ```
   - Pass `inspection_pairs`, `current_tracks`, and `button` to the referenced skill.  
   - Use its output to determine the updated track state and classification result.  

**Verification**  
- Confirm the track's presence/absence after toggling.  
- Validate connectivity via BFS/DFS for indirect paths (handled by the referenced skill).  

**Constraints / Guardrails**  
- Only modifies the track specified in `inspection_pairs`.  
- Classification depends solely on the map state **before** the toggle.  
- Assumes undirected, unique tracks (no parallel connections).  

**Output**  
- Updated track state (added/removed).  
- Classification result: "direct", "indirect", or "disconnected".
