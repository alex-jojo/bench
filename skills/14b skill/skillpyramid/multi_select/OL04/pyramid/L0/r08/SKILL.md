---
name: multi-select-ol04-r08
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Established Rules:**
1. **Section `a` (Appointment)** is always required, regardless of other factors.  
   - *Evidence*: `a` was added in the first step and contributed to task success. No exceptions observed in this instance.

2. **Section `x` (Referral award)** is added when `support_requested` is true.  
   - *Evidence*: The employee requested relocation support (`support_requested = true`), and `x` was included in the successful draft.

3. **Section `y` (Anniversary benefit)** is added when `normally_remote` is false.  
   - *Evidence*: The employee works on-site (`normally_remote = false`), and `y` was included in the successful draft.

**Unresolved Cases:**
- **Section `d` (Equipment handover)** was added despite `company_equipment = false` (no equipment issued).  
  - *Status*: *Untested possibility*. The evidence does not confirm whether `d` is required regardless of `company_equipment` or if this was a contextual exception. Further data is needed to determine if this is a general rule or an isolated case.

**Excluded Alternatives:**
- **Section `c` (Training schedule)** was not added, though `cohort_training = true`.  
  - *Status*: *Ruled out by evidence*. The successful draft did not include `c`, suggesting it is not required when `cohort_training` is true. Alternative explanations (e.g., policy exceptions) are preserved but not supported by this instance.

**Policy Note:** A single example cannot confirm always/never rules. For instance, `d`’s inclusion when `company_equipment = false` remains unverified. Always validate against additional cases.
