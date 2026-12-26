---
name: state-prediction-r11-h10
description: |
  Skill: Toggle Inspection Pair Track Based on Relationship
---

### Skill: Toggle Inspection Pair Track Based on Relationship

**Supported Rules:**
- **K1 (AB):** If the relationship between A and B is **direct** (track AB exists), pressing K1 **removes AB**. If the relationship is **indirect** or **disconnected**, pressing K1 **adds AB**.
- **K2 (CD):** If the relationship between C and D is **disconnected** (no track CD exists), pressing K2 **adds CD**. If the relationship is **direct** (track CD exists), pressing K2 **removes CD**.
- **K3 (BE):** If the relationship between B and E is **disconnected**, pressing K3 **adds BE**. If the relationship is **direct**, pressing K3 **removes BE**.

**Applicability:**
- These rules are supported by the trajectory **H10**:
  - **Step 2 (K1):** Before state includes AB (direct), pressing K1 removes AB.
  - **Step 7 (K2):** Before state lacks CD (disconnected), pressing K2 adds CD.
  - **Step 6 (K3):** Before state includes BE (direct), pressing K3 removes BE (though the after state shows AC added, this may be a secondary effect or anomaly).

**Unresolved Cases:**
- **Step 0 (K2):** CD is direct, but the after state retains CD and removes AD instead. This contradicts the rule, suggesting either an untested edge case or a secondary rule not captured by the trajectory.
- **Step 4 (K2):** CD is disconnected, but the after state adds BE instead of CD. This may indicate a secondary rule or contextual dependency not observed in the provided data.

**Conclusion:**  
The primary rule is to **toggle the inspection pair's track** (add/remove) based on its pre-press relationship. Conflicting steps (e.g., step 0 and step 4) suggest that additional context or rules may apply, but the trajectory supports the core behavior for K1 and K2.
