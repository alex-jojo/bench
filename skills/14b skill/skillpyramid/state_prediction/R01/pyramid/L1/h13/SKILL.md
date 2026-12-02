---
name: state-prediction-r01-h13
description: |
  Skill: Button Press Effects on Track Map (with toggle reuse)
---

### Skill: Button Press Effects on Track Map

**Observed Rules:**
- **K1 (AB):**  
  - *When pressed:* [reuse skill: toggle-inspection-pair-track | when: K1 pressed | provides: toggle AB track]  
  - **Uncertainty:** Historical data shows K1 sometimes affects AE instead of AB (e.g., h03).  

- **K2 (CD):**  
  - *When pressed:* [reuse skill: toggle-inspection-pair-track | when: K2 pressed | provides: toggle CD track]  
  - **Uncertainty:** Historical data shows K2 sometimes affects BC/AD instead of CD (e.g., h03).  

- **K3 (BE):**  
  - *When pressed:* [reuse skill: toggle-inspection-pair-track | when: K3 pressed | provides: toggle BE track]  
  - **Uncertainty:** Historical data shows K3 sometimes removes DE instead of BE (e.g., h03).  

**Unresolved Cases:**  
- The inspection_pairs mapping (K1: AB, K2: CD, K3: BE) does not consistently align with observed effects. This suggests buttons may affect tracks unrelated to their inspection pairs, or the mapping may be misinterpreted.  

**Applicability:**  
- Rules are derived from H13's steps, where each button press alters specific tracks. However, the relationship between inspection_pairs and observed effects remains ambiguous.  

**Note:** The trajectory indicates button presses can modify tracks not directly tied to their inspection pairs. Further testing is needed to confirm consistent behavior.
