---
name: multi-select-ol11-r19
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Sections "a" (Appointment)** and **"b" (Onboarding contact)** are consistently required for all onboarding tasks, regardless of specific employee conditions. These were added first in the trajectory and rewarded, indicating their universal applicability.
- **Section "y" (Anniversary benefit)** is included when **`cross_city_move` is true**, even if **`support_requested` is false**. This was observed in the trajectory, where the employee moved from another city, and "y" was added and accepted as part of the successful submission.

**Applicability:**
- The inclusion of "y" aligns with the condition **`cross_city_move = true`**, suggesting a policy link between relocation and anniversary benefits, independent of relocation support requests.
- Sections "c" (Training schedule) and "d" (Equipment handover) were not tested in this instance, though **`cohort_training = true`** and **`company_equipment = true`** might imply their relevance. However, the evidence does not confirm their necessity here, leaving them as unresolved alternatives.

**Unresolved Cases:**
- **Section "e" (Relocation support)** is excluded because **`support_requested = false`**, but this does not rule out other scenarios where **`cross_city_move = true`** and **`support_requested = true`** might require it.
- **Sections "c" and "d"** remain untested in this case and may depend on other unobserved policy conditions.

**Citations:**
- Trajectory R19: Added "a", "b", and "y" with rewards, submitted successfully. Excluded "e" (no support request) and untested "c" and "d".  
- Policy: Section applicability depends on facts, not names. "y" was included despite no mention of anniversaries, implying a hidden rule tied to **`cross_city_move`**.
