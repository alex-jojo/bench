---
name: state-prediction-r01-h06
description: |
  Skill: Track Relationship Classification Based on Button Presses
---

### Skill: Track Relationship Classification Based on Button Presses

**Supported Rules:**
- **Direct Connection:** If the track between the pair (from `inspection_pairs`) exists before the button press, the relationship is **direct**.  
- **Disconnected:** If the track does not exist and no indirect path exists via other stations, the relationship is **disconnected**.  
- **Indirect Path:** If the track does not exist but an indirect route exists through other stations, the relationship is **indirect**.  

**Applicability:**
- The rule applies to the pairs in `inspection_pairs` (AB, CD, BE).  
- **Direct** is confirmed when the track exists in the pre-press state.  
- **Disconnected** is the default when the track is absent and no indirect route exists (as observed in the trajectory).  
- **Indirect** is possible but not confirmed in the provided data.  

**Unresolved Cases:**
- **Indirect Paths:** The trajectory does not include cases where indirect routes exist. For example, if the pair were A and D with tracks AB and BD, the relationship would be indirect. However, the given data only shows scenarios where indirect paths are absent.  
- **Button Effects:** The same button press toggles the track for its assigned pair. This is consistent across all steps in the trajectory.  

**Evidence from Trajectory H06:**
- **Step 1 (K3: BE):** Track BE exists → **direct**.  
- **Step 2 (K1: AB):** Track AB exists → **direct**.  
- **Step 3 (K2: CD):** Track CD absent, no indirect path → **disconnected**.  
- **Step 4 (K1: AB):** Track AB absent, A isolated → **disconnected**.  
- **Step 5 (K2: CD):** Track CD absent, no indirect path → **disconnected**.  

**Conclusion:**  
The skill is valid for the given data, but **indirect** relationships remain untested. The evidence rules out indirect paths in the provided trajectory, but other scenarios may require further analysis.

## Purpose
Classifies the relationship between stations in an inspection pair before a button press using track toggle logic.

## When to Use
- When assessing the state of a track before a button press.
- When determining the effect of a button press on connectivity.

## Inputs / Expected Context
- The current map state (track presence/absence).
- The inspection pair assigned to the button (e.g., "AB", "CD", "BE").

## Workflow
1. **Invoke Track Toggle Logic**:  
   [reuse skill: track-toggle-classification | when: track state evaluation | provides: classification and toggle]  
   - This skill checks track presence, classifies the relationship (direct, indirect, disconnected), and toggles the track.  
2. **Output Classification**:  
   - Returns the classification (direct, indirect, disconnected) of the inspection pair before the toggle.  

## Verification
- Confirm the classification aligns with the map state before the press.  
- Validate the toggle action matches the expected track presence/absence change.

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Relies on the `track-toggle-classification` skill to handle indirect path detection.  

## Output
- The classification of the inspection pair (direct, indirect, disconnected) before the toggle.
