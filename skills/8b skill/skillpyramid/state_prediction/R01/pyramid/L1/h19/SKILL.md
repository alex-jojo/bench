---
name: state-prediction-r01-h19
description: |
  Skill: Button Press Toggles Track Between Inspection Pair Stations using classification
---

### Skill: Button Press Toggles Track Between Inspection Pair Stations

**Applicability**:  
Pressing a button toggles the track between the two stations in its inspection pair. This behavior is supported by the trajectory where the track's presence/absence aligns with the inspection pair (e.g., K1: AB in step 2). The classification skill ensures accurate pre-toggle relationship assessment.

**Observations**:  
- **Step 1 (K2: CD)**: Before press, CD is present. After press, CD remains, but AC is removed. This contradicts the expected toggle of CD, suggesting either a data inconsistency or an untested possibility that the button affects a different track.  
- **Step 2 (K1: AB)**: Before press, AB is absent. After press, AB is added, aligning with the rule.  
- **Step 3 (K3: BE)**: Before press, BE is absent. After press, BE is not explicitly mentioned, but the map changes suggest indirect effects.  

**Unresolved Cases**:  
- The first step's effect (removing AC) does not match the inspection pair (CD), suggesting either a data inconsistency or an untested possibility that the button affects a different track.  

**Conclusion**:  
The skill is partially supported by the trajectory. While the toggle behavior is evident in some steps, discrepancies in others highlight the need for further testing. The rule applies when the inspection pair's track is directly toggled, but alternative explanations (e.g., unintended track changes) remain possible.

## Workflow
1. [reuse skill: track-toggle-classification | when: inspecting button press | provides: relationship classification and toggle]  
2. Confirm the track's presence/absence matches the toggle action.  
3. Validate the classification aligns with the map state before the press.  

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.
