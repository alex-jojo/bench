---
name: state-prediction-r07-h10
description: |
  Skill: Button Effects and Pre-Press Relationships with toggle reuse
---

### Skill: Button Effects and Pre-Press Relationships  
**Supported Rules:**  
- **K1 (AB):** Toggles the AB track (adds if absent, removes if present).  
- **K2 (CD):** Toggles the CD track (adds if absent, removes if present).  
- **K3 (BE):** Toggles the BE track (adds if absent, removes if present).  

**Applicability:**  
- The rules are derived from the trajectory's first step, where pressing **K2 (CD)** removed the CD track (initially present).  
- Pressing **K3 (BE)** in the second step added BE (not present before).  
- Pressing **K1 (AB)** in the final step removed AB (present before).  

**Pre-Press Relationship for K2 (CD):**  
- **Direct:** CD was present in the initial map (`["AB", "AC", "BC", "CD"]`), so the stations C and D had a direct track.  

**Unresolved Cases:**  
- The second step’s after-state includes **DE** instead of **BE**, conflicting with the expected effect of K3. This could indicate a typo in the trajectory or an unobserved rule (e.g., K3 might also affect DE, though this contradicts the inspection_pairs).  
- The terminal reward is **0**, suggesting the goal (`["AC", "BC", "BE", "DE"]`) was not achieved within the budget, possibly due to incorrect steps or missing tracks (e.g., BE/DE not being added).  

**Citation:** Trajectory H10, steps 1–4.

## Workflow
1. Identify the inspection pair (e.g., "AB" for K1).  
2. [reuse skill: toggle-inspection-pair-track | when: button press and inspection pair known | provides: track toggle]  
3. Update the map state to reflect the toggled track.  

## Verification
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.  
- Ensure no other tracks are modified outside the inspection pair.  

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.  
- Does not handle indirect connections or other track modifications beyond the inspection pair.
