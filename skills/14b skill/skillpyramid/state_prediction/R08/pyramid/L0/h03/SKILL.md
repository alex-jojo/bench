---
name: state-prediction-r08-h03
description: |
  Skill: Button Press Effects and Track Modifications
---

### Skill: Button Press Effects and Track Modifications

**Observed Rules from Trajectory H03:**

1. **K1 (AB):**  
   - **If the relationship between A and B is *indirect* (no direct track, but connected via other stations), pressing K1 adds a direct track between A and B.**  
     - Example: Step 5: Before press, A and B are disconnected (no AB track). Pressing K1 adds AB.  
   - **If the relationship is *direct* (AB track exists), pressing K1 removes a track connected to B (e.g., BD).**  
     - Example: Step 6: AB is present. Pressing K1 removes BD (a track connected to B).

2. **K3 (BE):**  
   - **If the relationship between B and E is *direct* (track BE exists), pressing K3 removes BE.**  
     - Example: Step 3: BE is present. Pressing K3 removes it.

3. **K2 (CD):**  
   - **If the relationship between C and D is *disconnected* (no CD track), pressing K2 adds a track connected to D (e.g., DE).**  
     - Example: Step 4: CD is not present. Pressing K2 adds DE (connected to D).  
   - **If the relationship is *indirect* (e.g., C connected to B, D connected to B), pressing K2 removes a track connected to C (e.g., BC).**  
     - Example: Step 1: C is connected to B (BC). Pressing K2 removes BC.

**Unresolved Cases:**  
- K2's behavior when CD is *directly* connected (e.g., CD exists) is untested.  
- K1's behavior when the relationship is *disconnected* but not via indirect paths (e.g., completely disconnected) is untested.  

**Evidence:**  
- Trajectory H03 confirms the rules for K1 (steps 5 and 6), K3 (step 3), and partial K2 behavior (steps 1 and 4).  
- Failed episodes (e.g., step 6 removing BD instead of AB) suggest K1's action depends on the inspection pair's relationship and other connected tracks.  

**Conclusion:**  
Pressing a button toggles the inspection pair's direct track if the relationship is indirect or direct, but may also remove other tracks connected to the pair's stations depending on the pre-press relationship.
