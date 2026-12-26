---
name: state-prediction-r05-h10
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules:**

1. **K1 (AB):**  
   - **If AB is indirect** (connected via other stations), **remove a track connected to A** (e.g., `AC` in trajectory H10-step3).  
   - *Untested:* Effects for direct or disconnected AB relationships.

2. **K2 (CD):**  
   - **If CD is indirect** (connected via other stations), **add a track connected to C** (e.g., `BC` in H10-step2).  
   - *Untested:* Effects for direct or disconnected CD relationships.

3. **K3 (BE):**  
   - **If BE is disconnected**, **add a track connected to E** (e.g., `CE` in H10-step1).  
   - **If BE is indirect** (connected via other stations), **add the direct BE track** (e.g., `BE` in H10-step4).  
   - *Untested:* Effects for direct BE relationships.

**Application:**  
When pressing a button, first classify the relationship of its inspection pair (direct/indirect/disconnected). Apply the corresponding edit (add/remove) as per the above rules. Unresolved cases (e.g., direct relationships) remain untested in this trajectory.  

**Evidence:**  
- H10-step1: K3 (BE) added `CE` when BE was disconnected.  
- H10-step2: K2 (CD) added `BC` when CD was indirect.  
- H10-step3: K1 (AB) removed `AC` when AB was indirect.  
- H10-step4: K3 (BE) added `BE` when BE was indirect.
