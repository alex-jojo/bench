---
name: state-prediction-r09-h01
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Rules Identified from Trajectory H01:**

1. **K3 (BE) when BE is *indirect* (no direct track, connected via BC-CE):**  
   - **Edit:** Remove **AD**.  
   - **Observation:** Step 1 removes AD after pressing K3 when B and E are indirectly connected.  

2. **K2 (CD) when CD is *disconnected* (no route between C and D):**  
   - **Edit:** Add **BD**.  
   - **Observation:** Step 2 adds BD after pressing K2 when C and D are disconnected.  

3. **K2 (CD) when CD is *indirect* (connected via B or E):**  
   - **Edit:** Add **AC**.  
   - **Observation:** Step 4 adds AC after pressing K2 when C and D are indirectly connected (via B or E).  

4. **K1 (AB) when AB is *direct* (track AB exists):**  
   - **Edit:** Add **DE**.  
   - **Observation:** Step 3 adds DE after pressing K1 when A and B are directly connected.  

**Unresolved Cases:**  
- No evidence yet for K3 when BE is *direct* or *disconnected*.  
- No evidence for K1 when AB is *indirect* or *disconnected*.  
- No evidence for K2 when CD is *direct*.  

**Application:**  
Use the above rules to infer edits based on the relationship of the inspection pair before pressing the button. Prioritize observed rules, but remain cautious about untested scenarios.  

**Cited Trajectory:**  
- **H01:** Steps 1–4 confirm the above edits and relationships.
