---
name: state-prediction-r09-h10
description: |
  Skill: Button Action Rules and Relationship Classification
---

### Skill: Button Action Rules and Relationship Classification

**Rules:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Applicability:**  
Each button press toggles the track between its assigned pair (e.g., K2 toggles CD). The pre-press relationship of the inspection pair is determined by whether the track exists in the current map.  

**Classification Logic:**  
- **Direct:** The inspection pair’s track exists (e.g., CD in the initial map).  
- **Indirect:** The inspection pair’s track is absent, but the stations are connected via other tracks (e.g., after removing CD in the first step).  
- **Disconnected:** The inspection pair’s track is absent, and no other routes connect the stations (e.g., after pressing K2 again in step 2, CD is absent and no other route exists between C and D).  

**Observations from Trajectory H10:**  
- **Step 1 (K2):** CD exists → **direct** (before press). Pressing K2 removes CD (track absent).  
- **Step 2 (K2):** CD is absent → **disconnected** (before press). Pressing K2 adds CD (track present).  
- **Step 3 (K1):** AB is absent → **disconnected** (before press). Pressing K1 adds AB (track present).  

**Unresolved Case:**  
In step 2, the after-state shows BD added instead of CD. This contradicts the expected toggle of CD. However, the terminal reward indicates the goal was achieved, suggesting the trajectory is valid. This discrepancy may arise from an error in the trajectory or an unobserved rule (e.g., K2 might toggle BD instead of CD).  

**Conclusion:**  
The rules are valid for the majority of cases, but edge scenarios (e.g., step 2) require further investigation. The skill supports classification based on the inspection pair’s track existence before the press.
