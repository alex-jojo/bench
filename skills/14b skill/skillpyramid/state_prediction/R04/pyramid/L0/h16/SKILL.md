---
name: state-prediction-r04-h16
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Supported Rules:**

1. **K2 (CD):**  
   - **If the relationship between C and D is disconnected (no direct track):** Add the CD track.  
   - **If the relationship is direct (CD exists):** Remove the CD track.  
   *Evidence:*  
   - Step 3: CD added when disconnected.  
   - Step 6: CD removed when direct.  

2. **K3 (BE):**  
   - **If the relationship between B and E is direct (BE exists):** Remove the BE track.  
   - **If the relationship is indirect (B and E are connected via other stations):** Add a track that connects one of the inspection pair's stations (B or E) to a new station.  
   *Evidence:*  
   - Step 2: BE removed when direct.  
   - Step 4: AC added (connects A to C, possibly aiding B-E connectivity).  
   - Step 7: DE added (connects D to E, aiding B-E connectivity).  

3. **K1 (AB):**  
   - **If the relationship between A and B is disconnected (no direct track):** Add the AB track.  
   - **If the relationship is direct (AB exists):** The effect is **unresolved** (inconsistent actions observed, e.g., added CE in Step 5, removed AD in Step 8).  

**Unresolved Cases:**  
- K1's behavior when the inspection pair (AB) is direct is ambiguous. The button may target unrelated tracks (e.g., AD, CE) without clear rules. Further data is needed to confirm.  

**Applicability:**  
- Rules for K2 and K3 are consistently supported by the trajectory.  
- K1's rule is partially supported but requires more evidence to generalize.  

**Observations:**  
- Trajectory H16 demonstrates that K2 and K3 follow predictable toggle rules based on the inspection pair's relationship.  
- K1's actions suggest a possible dependency on the goal state, but this is untested and unresolved.  

This skill can guide future button presses for K2 and K3, while K1 requires further investigation.
