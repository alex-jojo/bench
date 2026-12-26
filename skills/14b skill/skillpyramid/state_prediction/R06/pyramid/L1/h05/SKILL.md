---
name: state-prediction-r06-h05
description: |
  Skill: K3 adds BE when BE is indirectly connected (delegates to shared edit)
---

### Skill: K3 adds BE when BE is indirectly connected (delegates to shared edit)

**Supported Rules:**
- **K3 (BE) edit** is governed by the [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Unresolved Cases:**
- **K1 (AB)** and **K2 (CD)**: No consistent rule is established from this trajectory.  
  - Example: In step 2 of H05, K1 (AB) adds **CD** (not AB) when AB is indirectly connected. In step 1, K2 (CD) adds **DE** (not CD) when CD is disconnected. These actions do not follow a clear pattern tied to the inspection pair or their relationship.  
  - **Untested possibilities**: K1/K2 might toggle tracks unrelated to their inspection pairs, or their rules depend on other unobserved factors (e.g., proximity to the goal).  

**Evidence:**
- **H05**: Confirms K3 adds BE when BE is indirectly connected via the shared edit logic.  
- **No evidence** for K1/K2 rules in this trajectory.  

**Conclusion:**  
Use the **k3-be-relationship-edit** shared skill to handle K3 button actions for BE inspection pair. For K1/K2, further observations are needed to determine their rules.
