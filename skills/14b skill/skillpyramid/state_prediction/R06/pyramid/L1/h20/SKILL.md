---
name: state-prediction-r06-h20
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Supported Rules:**
- **K3 (BE):**  
  [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: edit BE track based on B-E relationship state]  
  *Evidence:* Steps 3 (removed BE when direct), 8 (added BE when disconnected).

- **K1 (AB):**  
  - **Disconnected (no direct/indirect path):** Adds the direct track **AB**.  
  *Evidence:* Step 5 (added AB when disconnected).  
  - **Indirect (connected via other stations):** Action is **untested** (no consistent rule observed).  

- **K2 (CD):**  
  - **Disconnected (no direct/indirect path):** Adds a track **connected to D** (e.g., **DE** in Step 1).  
  - **Direct (track exists):** Adds a track **connected to C** (e.g., **BC** in Step 6).  
  *Evidence:* Steps 1 (added DE when CD was disconnected), 6 (added BC when CD was direct).  

**Unresolved Cases:**  
- K1's behavior when the inspection pair (AB) is **indirect** (e.g., Step 2) is **untested**; the action (adding CD) does not align with the inspection pair or its relationship.  
- K2's edits (e.g., DE, BC) are **not the inspection pair (CD)** but are **connected to one of its stations**. This suggests a rule involving **station-specific edits**, but it is **not fully validated** due to limited data.  

**Applicability:**  
- Rules for **K3** are **confirmed** by trajectory H20 via reuse of `k3-be-relationship-edit`.  
- Rules for **K1 (disconnected)** and **K2** are **tentative** and require further validation.  

**Trajectory ID:** H20  
**Observations:**  
- K3 behavior is now encapsulated in `k3-be-relationship-edit` (see reuse reference).  
- K1 adds AB when disconnected but has no observed rule for indirect cases.  
- K2 adds tracks connected to C or D, depending on CD's state.
