---
name: state-prediction-r10-h11
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
1. **K1 (AB):**
   - **Disconnected:** Add AB (e.g., step 2: H11).
   - **Direct:** Remove a track connected to A or B (e.g., step 7: H11 removed AE).

2. **K2 (CD):**
   - **Direct:** Remove CD (e.g., step 1: H11).
   - **Disconnected:** Add BC (e.g., step 4: H11).  
     *Unresolved case:* Step 5 (H11) had no change despite CD being disconnected; possible target track (CD?) not tested.

3. **K3 (BE):**
   - **Disconnected:** Add BE (e.g., step 3: H11).
   - **Direct:** Add AC (e.g., step 6: H11).

**Applicability:**
- Rules apply to the inspection pair’s relationship (direct/indirect/disconnected) before the press.
- Edits target tracks related to the inspection pair (e.g., BC for K2, AC for K3) or connected stations (e.g., AE for K1).

**Unresolved Cases:**
- Step 5 (H11): K2 pressed when CD was disconnected, but no change occurred. Could indicate a different target track (e.g., CD) or an untested rule variant. Not enough evidence to confirm. 

**Trajectory Evidence:**
- **H11** confirms rules for K1 (steps 2,7), K2 (steps 1,4), and K3 (steps 3,6).  
- Step 5 (H11) remains ambiguous for K2.  

**Conclusion:**  
Apply the above rules for K1, K2, and K3 based on the inspection pair’s pre-press relationship. Treat step 5 (H11) as an untested case for K2.
