---
name: state-prediction-r06-h03
description: |
  Skill: Button Effect and Relationship Classification with Reuse
---

### Skill: Button Effect and Relationship Classification

**Rules:**
- **K1 (AB):** Adds AB if absent; removes AB if present.  
- **K2 (CD):** Adds CD if absent; removes CD if present.  
- **K3 (BE):** Adds BE if absent; removes BE if present.  

**Applicability:**
- **Pre-press Relationship for K1 (AB):**  
  [reuse skill: track-presence-connectivity-check | when: checking AB | provides: relationship]  
- **Pre-press Relationship for K2 (CD):**  
  [reuse skill: track-presence-connectivity-check | when: checking CD | provides: relationship]  
- **Pre-press Relationship for K3 (BE):**  
  [reuse skill: track-presence-connectivity-check | when: checking BE | provides: relationship]  

**Observations from Trajectory H03:**
- **K1 (AB):**  
  - **Step 3:** Pressing K1 added AB (previously absent).  
  - **Step 6:** Pressing K1 removed AB (previously present).  
  - **Conclusion:** K1 toggles AB.  
- **K2 (CD):**  
  - **Step 1:** Pressing K2 removed CD (but CD was absent initially). This suggests an untested possibility (e.g., unintended side effects or misinterpretation of the edit target).  
- **K3 (BE):**  
  - **Step 2:** Pressing K3 added BE (previously absent).  
  - **Step 4:** Pressing K3 removed BE (previously present).  
  - **Conclusion:** K3 toggles BE.  

**Unresolved Cases:**
- **K2 (CD):** The initial state lacked CD, yet pressing K2 removed AC (unrelated to CD). This could indicate an error in the trajectory or an untested rule (e.g., the button affects a different track).  

**Skill Summary:**  
Pressing K1 toggles AB (direct connection). K2 and K3 toggle their respective pairs (CD and BE). Pre-press relationships for AB and CD are indirect, while BE is disconnected. Trajectory H03 confirms K1 and K3 follow toggle rules, but K2's effect remains ambiguous.
