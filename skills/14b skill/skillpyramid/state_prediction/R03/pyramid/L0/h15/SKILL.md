---
name: state-prediction-r03-h15
description: |
  Provisional Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Provisional Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H15:**

1. **K1 (AB):**  
   - **Direct (AB exists):** Removes AB.  
   - *Evidence:* Step 4 of H15 (before: AB present → after: AB removed).  

2. **K2 (CD):**  
   - **Disconnected/Indirect (CD not present or no direct track):** Adds CD.  
     *Evidence:* Step 2 of H15 (CD added when absent).  
   - **Direct (CD exists):** Adds AE (untested possibility; only observed once in Step 5).  
     *Evidence:* Step 5 of H15 (CD present → AE added).  

3. **K3 (BE):**  
   - **Direct (BE exists):** Removes BE.  
     *Evidence:* Step 1 of H15 (BE removed when present).  
   - **Disconnected (no path between B and E):** Adds DE.  
     *Evidence:* Step 3 of H15 (BE disconnected → DE added).  
   - **Indirect (path exists between B and E):** Removes AE.  
     *Evidence:* Step 6 of H15 (B-E connected via A/D → AE removed).  

**Unresolved Cases:**  
- K2’s effect when CD is direct (adding AE) is untested beyond H15.  
- K3’s target track when disconnected (e.g., DE) may vary depending on network topology.  

**Applicability:**  
These rules apply to the observed trajectory H15. Further testing is needed to confirm consistency, as single examples cannot establish universal behavior.  

**Note:**  
Always verify the pre-press relationship (direct/indirect/disconnected) for the inspection pair before applying the rule.
