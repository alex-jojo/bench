---
name: state-prediction-r03-h20
description: |
  Provisional Skill for Instance H20
---

### Provisional Skill for Instance H20

**Supported Rules:**
- **K1 (AB):**
  - If the relationship between A and B is **indirect** (connected via other stations), the button **removes a track connected to B** (e.g., BE in step 1 of H20).
  - If the relationship is **disconnected** (no path), the button **adds a track connected to A** (e.g., AC in step 3 of H20).

- **K2 (CD):**
  - If the relationship between C and D is **disconnected**, the button **removes a track connected to D** (e.g., BD in step 2 of H20).
  - If the relationship is **indirect** (path via other stations), the button **adds the CD track** (e.g., step 4 of H20).

**Unresolved Cases:**
- **K2 (CD) when relationship is direct (CD present):**  
  In step 5 of H20, pressing K2 (CD) when the relationship is direct resulted in adding **AE** (unrelated to CD). This action is untested and does not align with previous patterns. No rule is supported for this scenario.

**Evidence:**
- Trajectory **H20** confirms the above rules for K1 and K2 in indirect/disconnected states.
- Step 5 of H20 highlights an untested possibility for K2 when the relationship is direct.
