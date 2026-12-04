---
name: multi-select-ol07-r05
description: |
  Provisional Skill: Section Inclusion Based on Attributes
---

### Provisional Skill: Section Inclusion Based on Attributes

**Supported Rules:**
- **Section `a` (Position & Start Date):** Always required. Included in the draft and rewarded (Trajectory R05, step 1).
- **Section `b` (Contact Info):** Always required. Included and rewarded (R05, step 2).
- **Section `c` (Training Details):** Required when `cohort_training` is true. Included and rewarded (R05, step 3).
- **Section `e` (Relocation Info):** Required when `cross_city_move` is true. Included and rewarded (R05, step 4).

**Unresolved Cases:**
- **Sections `d`, `f`, `g`, `h`, `i`, `j`:** Not included in the draft, but the task failed, suggesting missing required sections. For example:
  - **Section `i` (Handover Method/Date):** `handover_method` and `handover_date` are provided in the work order. If this section is required regardless of flags, its omission likely caused failure.
  - **Section `g` (Referral Code):** `referral_code` is present in the work order. Its absence may indicate a rule requiring it for all onboarding letters.
  - **Section `h` (Benefit Info):** `benefit_name` is provided. Missing this section may violate a policy requiring benefits disclosure.

**Evidence:**
- The draft included sections `a`, `b`, `c`, and `e` (rewarded steps), but task_success was false. This implies other required sections were omitted.
- No evidence rules out the necessity of sections `d`, `f`, `g`, `h`, `i`, or `j` in this context. The failure suggests they may be required under the policy, but their exact conditions remain unresolved.

**Alternative Explanations:**
- The policy might conditionally require sections like `i` (handover) only if `company_equipment` is false (as equipment issuance might bypass handover). However, this is untested.
- Sections `g` and `h` might be optional unless explicitly requested, but the work order includes their data, so their exclusion is unexplained.
