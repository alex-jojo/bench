---
name: state-prediction-r12-h09
description: |
  Skill: Button Edit Rules Based on Inspection Pair and Relationship
---

### Skill: Button Edit Rules Based on Inspection Pair and Relationship

**Supported Rules:**
1. **K1 (AB):**
   - **Disconnected:** Adds a track connected to **A** (e.g., `AE`).
   - **Indirect:** Adds the direct track `AB`.
   - **Direct:** Removes the direct track `AB` (observed in step 6, where `AB` was added after being absent).

2. **K2 (CD):**
   - **Direct:** Removes the direct track `CD` (observed in step 3, where `CD` was removed).
   - **Disconnected:** Adds the direct track `CD` (observed in step 5, where `CD` was added).

3. **K3 (BE):**
   - **Disconnected:** Adds a track connected to **B** (e.g., `BD`).
   - **Indirect:** Removes a track connected to **E** (e.g., `CE`).

**Applicability:**
- The rules are derived from trajectory **H09**, where button presses toggled tracks based on the relationship (direct/indirect/disconnected) between the inspection pair stations. For example:
  - **Step 1 (K1):** `AB` was disconnected → `AE` added.
  - **Step 3 (K2):** `CD` was direct → `CD` removed.
  - **Step 4 (K3):** `BE` was indirect → `CE` removed.

**Unresolved Cases:**
- **K1 Direct Relationship:** No evidence in the trajectory shows what happens when `AB` is already direct (e.g., if `AB` exists and the relationship is direct). The rule assumes this would trigger removal, but this requires further testing.
- **K3 Direct Relationship:** No observed case where `BE` is direct (e.g., `BE` exists). The rule assumes this would trigger a different edit, but this remains untested.

**Observations:**
- The trajectory confirms that the same button can have varying effects based on the current relationship, as seen in K1 (disconnected → indirect) and K2 (direct → disconnected). This aligns with the problem's note that the same action can have different effects in different states.
