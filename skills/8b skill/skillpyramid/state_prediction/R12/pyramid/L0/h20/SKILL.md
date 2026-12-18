---
name: state-prediction-r12-h20
description: |
  Skill: Button Edit Rules Based on Pre-Press Relationships
---

### Skill: Button Edit Rules Based on Pre-Press Relationships

**Supported Rules:**
1. **Button K1 (AB):**
   - **Disconnected (no direct/indirect route):** Add track **AE**.
   - **Indirect (connected via another station):** Add track **AB**.
   - **Direct (AB exists):** Remove track **AB**.

2. **Button K2 (CD):**
   - **Disconnected:** Add track **CD**.
   - **Direct (CD exists):** Remove track **CD**.

3. **Button K3 (BE):**
   - **Direct (BE exists):** Remove track **BE**.
   - **Disconnected:** Add track **BE**.

**Applicability:**
- These rules are derived from the trajectory `H20` and apply to the inspection pairs. For example, pressing **K1** when AB is disconnected (initial state) adds **AE**, while pressing **K1** when AB is indirect (after AE is added) adds **AB**.

**Unresolved Cases:**
- **K1's AE Addition:** The rule for K1 when AB is disconnected adds **AE**, but the rationale for selecting **AE** over other tracks (e.g., AC, AD) is not explicitly tied to the inspection pair **AB**. This could depend on hidden state logic not fully observable in the provided data.

**Observations:**
- **Trajectory H20** confirms the rules for K2 (CD toggles) and K3 (BE toggles). For K1, the rules align with steps 1–6, where the pre-press relationship (disconnected/indirect/direct) directly dictates the edit.  
- **Example:** In step 5, pressing **K1** when AB is indirect (via E) adds **AB**, achieving a direct route. This supports the rule for indirect relationships.  

**Note:** The skill assumes the same button-action relationship always applies, but edge cases (e.g., multiple indirect paths) may require further validation.
