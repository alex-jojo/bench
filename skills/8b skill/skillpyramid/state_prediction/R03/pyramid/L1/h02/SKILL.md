---
name: state-prediction-r03-h02
description: |
  Skill: Button Toggle Rules with Track Presence Check Reuse
---

### Skill: Button Toggle Rules with Track Presence Check Reuse  

**Supported Rules:**  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Applicability:**  
Each button press toggles the track between its assigned pair (direct relationship). For example, pressing **K1** adds/removes the AB track.  

**Observed Evidence:**  
- In **trajectory H02**, pressing **K3 (BE)** removes BE (step 1).  
- Pressing **K1 (AB)** removes AB (step 2), but the after list includes AB, suggesting a contradiction.  
- Pressing **K3 (BE)** again removes BE (step 3).  
- Pressing **K2 (CD)** removes CD (step 4).  

**Unresolved Cases:**  
- The step where **K1 (AB)** is pressed in step 2 appears to leave AB present, contradicting the expected toggle behavior. This could indicate:  
  1. A data entry error in the trajectory.  
  2. An untested possibility that the button affects other tracks (e.g., indirect relationships).  

**Conclusion:**  
The rules are consistent with most steps, but the discrepancy in step 2 highlights an unresolved ambiguity. Future tasks should verify the toggle behavior for K1 under varying states.

[reuse skill: track-presence-check | when: check track presence | provides: track existence status]
