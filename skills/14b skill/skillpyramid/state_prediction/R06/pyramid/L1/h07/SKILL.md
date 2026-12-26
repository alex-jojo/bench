---
name: state-prediction-r06-h07
description: |
  Provisional Skill for Button Press Effects with K3 Reuse
---

### Provisional Skill for Button Press Effects

**Observed Rules:**

- **K1 (AB):**
  - **Disconnected (A-B):** Pressing K1 **adds AB** (e.g., step 4: initial tracks AE, DE; after adding AB).
  - **Direct (AB present):** Pressing K1 **removes a track connected to A** (e.g., step 6: removes AE when AB is present).

- **K2 (CD):**
  - **Indirect (C-D connected via A):** Pressing K2 **removes a track connected to C** (e.g., step 1: removes AC).
  - **Disconnected (C-D):** Pressing K2 **adds a track connected to D** (e.g., step 2: adds DE).

- **K3 (BE):**
  [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Unresolved Cases:**
- K2's behavior when relationship is **direct (CD present)** is untested in this trajectory.
- K1's removal of non-AB tracks (e.g., AE) when AB is present lacks a clear general rule (e.g., step 6).

**Trajectory Evidence:**
- **H07** confirms K1 adds AB when disconnected (step 4) and removes AE when AB is direct (step 6).
- **H07** confirms K3 removes BE when direct (step 7) and removes AD when B-E are disconnected (step 3).
- **H07** confirms K2 removes AC when C-D are indirect (step 1) and adds DE when C-D are disconnected (step 2). 

**Conclusion:**  
This skill applies to the instance, but further testing is needed to confirm consistency, especially for untested cases like K2 with direct C-D relationships or K1's target track selection when AB is direct.
