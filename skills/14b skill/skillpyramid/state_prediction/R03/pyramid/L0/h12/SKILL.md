---
name: state-prediction-r03-h12
description: |
  Provisional Skill for Button Actions in Trajectory H12
---

### Provisional Skill for Button Actions in Trajectory H12

#### Supported Rules
1. **K3 (BE) Button**:
   - **Direct Relationship (BE exists)**: Remove **BE**.  
     *Observed in H12 step 1* (before: `BE` present → after: `BE` removed).
   - **Disconnected Relationship (BE absent)**: Add **DE**.  
     *Observed in H12 step 3* (before: `BE` absent → after: `DE` added).

2. **K2 (CD) Button**:
   - **Disconnected Relationship (C–D no path)**: Remove **BD**.  
     *Observed in H12 step 2* (before: C–D disconnected → after: `BD` removed).
   - **Indirect Relationship (C–D connected via E)**: Add **CD**.  
     *Observed in H12 step 4* (before: C–D connected via `CE` and `DE` → after: `CD` added).
   - **Direct Relationship (CD exists)**: Add **AE**.  
     *Observed in H12 step 5* (before: `CD` present → after: `AE` added).

3. **K1 (AB) Button**:
   - **Direct Relationship (AB exists)**: Remove **AD**.  
     *Observed in H12 step 6* (before: `AB` present → after: `AD` removed).

#### Applicability
- These rules apply **specifically to the trajectory H12** and are inferred from the observed transitions. For example, pressing **K2** when the relationship between **C–D** is disconnected (no path) removes **BD**, but this may not generalize to other maps unless confirmed by additional data.

#### Unresolved Cases
- **K2 (CD)**: The rule for **indirect** (C–D connected via E) and **disconnected** (no path) relationships are tested in H12, but the rule for **direct** (CD exists) is untested in other contexts (e.g., if CD is present but not connected via E).  
- **K1 (AB)**: Only tested when AB is direct (AB exists). The effect of pressing K1 when AB is disconnected (no track) is untested.
- **K3 (BE)**: The rule for **indirect** (B–E connected via other stations) is untested in this trajectory.

#### Summary
- **Tested**: K3 (direct → remove BE; disconnected → add DE), K2 (disconnected → remove BD; indirect → add CD; direct → add AE), K1 (direct → remove AD).
- **Untested**: K2 (direct → add AE in other scenarios), K1 (disconnected), K3 (indirect).  
- **Evidence**: Trajectory H12 steps 1–6 confirm these rules. Further data is needed to generalize.
