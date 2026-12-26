---
name: state-prediction-r05-h05
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationship
---

### Skill: Button Press Effects Based on Inspection Pair Relationship

**Supported Rules:**
- **K1 (AB):**  
  - *Disconnection Rule:* If **AB** is **disconnected**, pressing **K1** adds the track **AB** (e.g., step H05-5).  
  - *Direct Rule:* If **AB** is **direct**, pressing **K1** removes the track **AB** (not observed in this trajectory, but implied by the rule structure).  

- **K3 (BE):**  
  - *Disconnection Rule:* If **BE** is **disconnected**, pressing **K3** adds the track **BE** (e.g., step H05-6).  
  - *Direct Rule:* If **BE** is **direct**, pressing **K3** removes the track **BE** (not observed in this trajectory, but implied by the rule structure).  

- **K2 (CD):**  
  - *Direct Rule:* If **CD** is **direct**, pressing **K2** removes the track **CD** (e.g., step H05-1).  
  - *Disconnection/Indirect Cases:* Effects are **unresolved**. For example, when **CD** is **disconnected** (step H05-4), pressing **K2** removed **AE** (not **CD**), and when **CD** is **indirect** (step H05-2), pressing **K2** added **BC** (not **CD**). These outcomes suggest the rule may involve non-inspection-pair tracks or additional context not captured here.  

**Unresolved Cases:**  
- **K2** behavior when **CD** is **indirect** or **disconnected** is **not determined** by this trajectory. The edits (e.g., adding **BC** or removing **AE**) do not align with the inspection pair **CD**, suggesting potential dependencies on other factors or untested scenarios.  

**Observations:**  
- The trajectory confirms that **K1** and **K3** follow the pattern of toggling their inspection pair’s track (add if disconnected, remove if direct).  
- **K2** only confirms the direct case (removing **CD**), while indirect/disconnected cases show inconsistent edits, requiring further testing.  

**Trajectory Cited:**  
- H05: Steps 1, 2, 4–6 demonstrate the supported and unresolved rules for each button.
