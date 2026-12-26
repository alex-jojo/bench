---
name: state-prediction-r06-h10
description: |
  Provisional Skill with K3 rule delegated to shared capability
---

### Provisional Skill

**Rule for K3 (BE):**  
[reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Observations from Trajectory H10:**  
- In step 5, the relationship between B and E was indirect (connected via C and D). Pressing **K3** added **BE**, confirming the rule.  
- No evidence contradicts this rule in the provided trajectory.  

**Unresolved Cases:**  
- Rules for **K1 (AB)** and **K2 (CD)** are ambiguous. For example:  
  - Pressing **K2** in step 1 removed **AC** (unrelated to CD), while in step 2 added **DE** (also unrelated to CD).  
  - Pressing **K1** in step 3 added **CD** (unrelated to AB).  
- These actions may depend on other factors (e.g., track connectivity, budget constraints) not captured by the inspection pair's relationship alone.  

**Conclusion:**  
The K3 (BE) rule is now implemented via the shared capability `k3-be-relationship-edit`. Further data is needed to determine rules for **K1** and **K2**.
