---
name: multi-select-ol04-r12
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules (Established by Observations):**
1. **`d` (Equipment handover)** is required when **`company_equipment` is true** (confirmed in this case).
2. **`e` (Relocation support)** is included even when **`support_requested` is false** and **`cross_city_move` is false**, suggesting it may be required under other conditions (e.g., **`normally_remote` is true**).
3. **`a` (Appointment)** and **`c` (Training schedule)** are added regardless of specific fact values, possibly as mandatory defaults.
4. **`x` (Referral award)** is included when **`cross_city_move` is false**, though this is not explicitly stated in the policy.

**Unresolved Alternatives:**
- **`f` (Remote access)** was not added despite **`normally_remote` being true**. This may be untested or excluded by policy.
- **`b` (Onboarding contact)** and **`y` (Anniversary benefit)** were not selected, but no evidence rules them out in this context.

**Excluded Possibilities:**
- **`b` (Onboarding contact)** and **`f` (Remote access)** are not required in this scenario based on the successful outcome, but this does not confirm they are never needed.

**Citations:**
- Trajectory **R12** shows **`d`** and **`e`** added with **`company_equipment` true** and **`normally_remote` true**, respectively.
- Task success confirms **`a`**, **`c`**, and **`x`** were valid in this context.
