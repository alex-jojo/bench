---
name: state-prediction-r05-h07
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Rules Based on Inspection Pair Relationships:**

1. **K1 (AB):**
   - **Disconnected (no route between A and B):** Add track **AB**.  
     *(Observed in H07 step 6: added AB when A/B were disconnected.)*
   - **Indirect (connected via other stations):** Remove track **AC**.  
     *(Observed in H07 step 1: removed AC when A/B were indirectly connected via C.)*
   - **Direct (track AB exists):** Add track **DE**.  
     *(Observed in H07 step 7: added DE when AB was already present.)*  
     *⚠️ Unresolved: Only one instance; need more data to confirm consistency.*

2. **K2 (CD):**
   - **Direct (track CD exists):** Remove track **CD**.  
     *(Observed in H07 step 3: removed CD when CD was present.)*
   - **Disconnected (no route between C and D):** Remove track **AE**.  
     *(Observed in H07 step 5: removed AE when C/D were disconnected.)*  
     *⚠️ Unresolved: Only one instance; need more data to confirm consistency.*

3. **K3 (BE):**
   - **Disconnected (no route between B and E):** Add track **CE**.  
     *(Observed in H07 step 2: added CE when B/E were disconnected.)*
   - **Indirect (connected via other stations):** Add track **BE**.  
     *(Observed in H07 step 4: added BE when B/E were indirectly connected via C.)*  
     *⚠️ Unresolved: Only one instance for each case; need more data to confirm consistency.*

**Applicability:**  
- The effect of each button press depends on the **pre-press relationship** of its inspection pair (direct/indirect/disconnected).  
- Rules are derived from **H07** trajectory steps.  
- **Unresolved cases:** Rules for K1 (direct), K2 (disconnected), and K3 (disconnected/indirect) are based on single observations and may require further validation.  

**Example:**  
If K1 is pressed and A/B are disconnected, add AB (as in H07 step 6). If K2 is pressed and C/D are direct, remove CD (as in H07 step 3).
