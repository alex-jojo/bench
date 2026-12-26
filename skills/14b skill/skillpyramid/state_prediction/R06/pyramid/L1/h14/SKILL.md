---
name: state-prediction-r06-h14
description: |
  Skill: Toggle Inspection Pair Track Based on Relationship
---

### Skill: Toggle Inspection Pair Track Based on Relationship

**Observed Rules:**
- **K1 (AB):**  
  - If A and B are **disconnected**, add **AB** (e.g., step 2).  
  - If A and B are **directly connected**, remove **AB** (e.g., step 7).  

- **K3 (BE):**  
  [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

- **K2 (CD):**  
  - If C and D are **disconnected**, toggle **DE** (add in step 4, remove in step 5).  

**Unresolved Cases:**  
- K2's edit of **DE** instead of **CD** lacks a clear rationale.  
- K3's behavior is now fully consistent via reuse of `k3-be-relationship-edit`.  

**Evidence:**  
- **H14** steps 2, 3, 4, 5, 7 support the toggle rules for K1 and K2.  
- **H14** steps 1 and 6 are governed by the reusable `k3-be-relationship-edit` skill.  

**Conclusion:**  
The skill is to **toggle the inspection pair's track** (AB for K1, BE for K3, CD for K2) based on the relationship between the pair. The K3 behavior is now fully consistent via reuse of the `k3-be-relationship-edit` skill.
