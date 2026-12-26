---
name: state-prediction-r11-h19
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H19:**

1. **K2 (CD) Button:**
   - **If CD is direct (track exists):**  
     - *Effect:* Removes **AD** (a track connected to D but not part of the inspection pair).  
     - *Evidence:* Step 1: Initial tracks `["AC", "AD", "CD"]` → After pressing K2, `["AC", "CD"]` (AD removed).  
   - **If CD is disconnected (no track exists):**  
     - *Effect:* Adds **CD** (the inspection pair's track).  
     - *Evidence:* Step 5: Initial tracks `["AC", "AE", "DE"]` → After pressing K2, `["AC", "AE", "CD", "DE"]` (CD added).

2. **K1 (AB) Button:**
   - **If AB is disconnected (no route exists):**  
     - *Effect:* Removes **CD** (a track not directly related to AB).  
     - *Evidence:* Step 2: Initial tracks `["AC", "CD"]` → After pressing K1, `["AC"]` (CD removed).

3. **K3 (BE) Button:**
   - **If BE is disconnected (no route exists):**  
     - *Effect:* Adds **AE** (a track connecting E to A, indirectly aiding BE connectivity).  
     - *Evidence:* Step 4: Initial tracks `["AC", "DE"]` → After pressing K3, `["AC", "AE", "DE"]` (AE added).

**Unresolved Cases:**  
- The rules for K1 and K3 are based on a single observed instance each. Further data is needed to confirm if these effects are consistent across all states.  
- For K2, the choice of **AD** (instead of other tracks like AC or CD) when CD is direct remains unexplained and may depend on unstated criteria (e.g., track length, station degree).  

**Conclusion:**  
These rules are supported by the trajectory but are not universally confirmed. Future tasks should test whether K2's removal of AD is specific to this state or a general pattern.
