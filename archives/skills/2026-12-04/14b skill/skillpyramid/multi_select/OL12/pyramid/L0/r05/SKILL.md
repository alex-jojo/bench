---
name: multi-select-ol12-r05
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observations from Trajectory R05:**  
- **Included sections:** `a` (position/start date), `b` (contact info), `f` (access slot).  
- **Excluded sections:** No explicit evidence for sections related to relocation (e.g., `relocation_contact`, `relocation_deadline`) or equipment/cohort training.  
- **Incorrect inclusion:** Section `y` (benefit name) was added but earned 0 reward, suggesting it was not required under the current conditions.  

**Supported Rules:**  
1. **Always required:**  
   - Sections `a` and `b` are included when `position`, `start_date`, `contact_name`, and `contact_email` are present in the work order. These fields are universally required for onboarding letters.  

2. **Conditionally required:**  
   - Section `f` (access slot) is included when `access_slot` is provided, regardless of other flags. This may be tied to remote/on-site setup (`normally_remote` is true here).  

3. **Excluded under current conditions:**  
   - **Relocation-related sections** (e.g., `relocation_contact`, `relocation_deadline`) are **not required** when `support_requested` is false, even if `cross_city_move` is true.  
   - **Company equipment sections** are excluded when `company_equipment` is false.  

**Unresolved Alternatives:**  
- **Untested possibilities:**  
  - Whether `relocation_contact`/`relocation_deadline` are required if `support_requested` is true (not tested here).  
  - Whether `cross_city_move` alone (without `support_requested`) triggers additional sections.  

- **Evidence ruling out:**  
  - Section `y` (benefit name) is **not required** when `benefit_name` is present but unrelated to the employee’s role or flags (e.g., `referral_code` or `normally_remote`).  

**Note:** A single episode cannot confirm universal rules. For example, `access_slot` might be required only when `normally_remote` is true, but this needs validation across more cases.
