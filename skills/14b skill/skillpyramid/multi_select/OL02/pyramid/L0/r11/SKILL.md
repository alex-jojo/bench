---
name: multi-select-ol02-r11
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules from Observations (R11):**
1. **Section "a" (Appointment)** is included when a new employee starts on a specific date (e.g., 2027-08-09). The trajectory shows this was rewarded, suggesting it is **always required** for onboarding tasks involving a start date.
2. **Section "f" (Remote access)** is included when `normally_remote` is true. This aligns with the fact that the employee "usually works remotely," establishing a **conditional rule** for this section.
3. **Section "x" (Referral award)** is included when `cross_city_move` is true, even if `support_requested` is false. This suggests a **policy-driven inclusion** for relocation-related sections, independent of explicit support requests.

**Unresolved Alternatives:**
- **Excluded sections** like "d" (Equipment handover) and "e" (Relocation support) were not tested in this case. While `company_equipment` is true, the trajectory did not include "d," leaving its applicability **unconfirmed**. Similarly, "e" might be excluded due to `support_requested` being false, but this remains **untested**.
- **Untested possibilities** include whether "c" (Training schedule) is required for `cohort_training` or "b" (Onboarding contact) for general onboarding. The trajectory does not address these, so their inclusion remains **undetermined**.

**Conclusion:**  
This instance supports rules for "a," "f," and "x" based on specific facts. However, alternative explanations for unselected sections (e.g., "d" or "e") and untested sections (e.g., "b," "c") must be preserved. Policy dependencies may require further validation.
