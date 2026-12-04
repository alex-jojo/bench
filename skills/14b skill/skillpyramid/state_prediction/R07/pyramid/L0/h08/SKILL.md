---
name: state-prediction-r07-h08
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observations from Trajectory H08:**

1. **K3 (BE) When Disconnected (Step 1):**  
   - **Before:** B and E are disconnected (no direct/indirect route).  
   - **Action:** Pressing K3 adds **DE** (a track connecting E to D).  
   - **Implication:** When the inspection pair (BE) is disconnected, pressing K3 adds a track connected to **E** (possibly to establish an indirect route).  

2. **K3 (BE) When Direct (Steps 2 & 4):**  
   - **Before:** BE is directly connected (Step 2) or indirectly connected (Step 4).  
   - **Action:** Pressing K3 removes **AB** (a track connected to B).  
   - **Implication:** When the inspection pair (BE) is directly connected, pressing K3 removes a track connected to **B** (possibly to disrupt the direct route).  

3. **K1 (AB) When Direct (Steps 3 & 6):**  
   - **Before:** AB is directly connected (Step 3).  
   - **Action:** Pressing K1 adds **CE** (a track connecting C to E).  
   - **After:** AB is removed (Step 4).  
   - **Implication:** When the inspection pair (AB) is directly connected, pressing K1 may toggle unrelated tracks (e.g., adding CE or removing AB).  

4. **K2 (CD) When Direct (Step 5):**  
   - **Before:** CD is directly connected.  
   - **Action:** Pressing K2 removes **BD** (a track connected to D).  
   - **Implication:** When the inspection pair (CD) is directly connected, pressing K2 removes a track connected to **D**.  

**Supported Rules:**  
- **K3 (BE):**  
  - **Disconnection:** Adds a track connected to **E** (e.g., DE).  
  - **Direct Connection:** Removes a track connected to **B** (e.g., AB).  
- **K1 (AB):**  
  - **Direct Connection:** May toggle unrelated tracks (e.g., adding CE or removing AB).  
- **K2 (CD):**  
  - **Direct Connection:** Removes a track connected to **D** (e.g., BD).  

**Unresolved Cases:**  
- The exact track affected by K1 (AB) when the relationship is indirect or disconnected is untested.  
- The rule for K3 (BE) when the relationship is indirect (e.g., B and E connected via other stations) is untested.  

**Evidence from H08:**  
- Pressing K3 when BE is disconnected adds DE (Step 1).  
- Pressing K3 when BE is directly connected removes AB (Steps 2 & 4).  
- Pressing K2 when CD is directly connected removes BD (Step 5).  

**Conclusion:**  
The button press effects depend on the relationship (direct/indirect/disconnected) of the inspection pair, but the specific track modified often involves stations adjacent to one of the inspection pair's nodes. Further testing is needed to confirm consistency.
