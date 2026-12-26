---
name: state-prediction-r06-h11
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules from Trajectory H11:**

1. **K1 (AB):**
   - **If AB is *indirect* (connected via other stations):** Add **CD** (observed in Step 2).
   - **If AB is *disconnected* (no path):** Add **AB** (observed in Step 7).

2. **K2 (CD):**
   - **If CD is *disconnected* (no path):** Add **DE** (observed in Step 1).
   - **If CD is *direct* (track CD exists):** Add **BC** (observed in Step 5).

3. **K3 (BE):**
   - [reuse skill: k3-be-relationship-edit | when: pressing K3 with BE inspection pair | provides: modify BE track based on B-E relationship state]

**Applicability and Unresolved Cases:**
- These rules are derived from the single trajectory **H11** and apply to the specific button-relationship pairs observed here. For example:
  - K2's rule for *direct* CD (add BC) is supported once; further evidence is needed to confirm consistency.
  - K3's *disconnected* BE rule (remove AD) is untested in other contexts and may not generalize.
- **Unresolved cases:** No observations exist for K1 when AB is *direct* (no track AB exists in the trajectory). Similarly, K2's *indirect* CD case is untested.

**Citations:**
- **Step 1 (H11):** K2 (CD) added DE when CD was disconnected.
- **Step 2 (H11):** K1 (AB) added CD when AB was indirectly connected.
- **Step 3 (H11):** K3 (BE) removed BE when BE was direct.
- **Step 4 (H11):** K3 (BE) removed AD when BE was disconnected.
- **Step 5 (H11):** K2 (CD) added BC when CD was direct.
- **Step 6 (H11):** K3 (BE) added BE when BE was indirectly connected.
- **Step 7 (H11):** K1 (AB) added AB when AB was disconnected.
