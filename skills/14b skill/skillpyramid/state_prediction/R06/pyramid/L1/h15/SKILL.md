---
name: state-prediction-r06-h15
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rules from Trajectory H15:**

1. **K1 (AB):**
   - **Disconnected AB:** Add track **AB** (Step 2: Before: no AB; After: AB added).
   - **Direct AB:** Remove a track connected to **A** or **B** (Step 4: AE removed, connected to A).

2. **K3 (BE):**
   - [reuse skill: k3-be-relationship-edit | when: pressing K3 | provides: modify BE track based on B-E relationship state]

**Supported Rules:**
- **K1** toggles between adding AB (if disconnected) or removing a connected track (if direct).
- **K3** behavior is governed by the `k3-be-relationship-edit` skill, which handles adding/removing BE or connected tracks based on pre-press relationship status.

**Unresolved Cases:**
- The exact track removed when **K3** acts on disconnected BE is untested (only AD removed in Step 1).
- **K1** removing a track connected to A/B may vary depending on the map state (e.g., AE removed in Step 4, but other tracks like AC or AB could be targeted in other scenarios).

**Trajectory Evidence:**
- **H15 Steps 2 & 3** confirm **K1** adds AB (disconnected) and **K3** adds BE (indirect).
- **H15 Steps 1 & 4** show **K3** removes AD (E-connected) and **K1** removes AE (A-connected) when relationships are disconnected/direct, respectively.
