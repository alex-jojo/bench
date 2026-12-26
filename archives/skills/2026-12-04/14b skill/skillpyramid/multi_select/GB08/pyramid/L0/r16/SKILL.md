---
name: multi-select-gb08-r16
description: |
  Provisional Gift-Packing Skill for Profile-15
---

### Provisional Gift-Packing Skill for Profile-15

#### Applicability Rules
- **Item `c` (Birthday card):**  
  **Required when `birthday` is true.**  
  *Observation from R16:* The box lacked `c` despite `birthday: true`, contributing to the failed task.  
  *Uncertainty:* No evidence confirms whether `c` is always required for birthdays or if exceptions exist (e.g., member discounts, first-order exclusions).

- **Item `e` (Decorative ribbon):**  
  **Required when `gift_wrap` is true.**  
  *Observation from R16:* `e` was packed (correctly), but the task still failed, suggesting other missing or incorrect items.  
  *Uncertainty:* No evidence rules out `e` being optional in some cases (e.g., if `courier: true`).

- **Items `a` (Tea) and `b` (Cookies):**  
  **Untested possibility.**  
  *Observation from R16:* Both were packed but may be unneeded (task failure implies at least one was incorrect).  
  *Uncertainty:* No evidence confirms their inclusion or exclusion under the given profile.

- **Items `d`, `f`, `x`, `y`:**  
  **Not required in this profile.**  
  *Observation from R16:* None were packed, and no evidence suggests they should have been.

#### Packing and Sealing Procedure
1. Pack `c` (Birthday card) if `birthday: true`.  
2. Pack `e` (Decorative ribbon) if `gift_wrap: true`.  
3. Avoid packing `a` (Tea) and `b` (Cookies) unless confirmed by additional rules.  
4. Seal the box only when it contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainties
- **Item `c`:** Could be excluded if `member: true` or `first_order: true` overrides birthday requirements (untested).  
- **Items `a`/`b`:** Their presence might be tied to other attributes (e.g., `courier: false`), but no evidence confirms this.  
- **Task failure in R16:** The box lacked `c` (likely required) and included `a`/`b` (likely unneeded), but the exact cause cannot be isolated from this single example.  

*Cite:* R16 (steps 1–4, outcome `task_success: false`).
