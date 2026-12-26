---
name: multi-select-ol04-r10
description: |
  Provisional Skill
---

### Provisional Skill

**Supported Rules:**
- **Add "Appointment" (a)** when onboarding a new employee (always required for task completion, as seen in this case).
- **Add "Onboarding contact" (b)** if `cross_city_move` or `support_requested` is true (both true here).
- **Add "Equipment handover" (d)** regardless of `company_equipment` status (added even when `company_equipment` is false).
- **Add "Anniversary benefit" (y)** if `normally_remote` is true (this case had `normally_remote` = true, though the connection is inferred from the trajectory).

**Unresolved Alternatives:**
- The inclusion of "Anniversary benefit" (y) when `normally_remote` is true is based on this single example and not explicitly tied to policy. Other configurations (e.g., `normally_remote` = false) may require further testing.
- **"Relocation support" (e)** was not added despite `support_requested` = true, suggesting it may not be required under this policy. However, this is untested and could vary in other cases.

**Excluded Possibilities:**
- Sections like "Referral award" (x) or "Remote access" (f) were not added, and the evidence does not indicate they are required here. Their exclusion is consistent with the observed outcome. 

**Observations:**
- Trajectory IDs: `R10` (task_success = true with draft `["a", "b", "d", "y"]`).
- The evidence supports the inclusion of a, b, d, and y in this context but does not confirm universal rules. Alternative explanations (e.g., policy dependencies) remain plausible.
