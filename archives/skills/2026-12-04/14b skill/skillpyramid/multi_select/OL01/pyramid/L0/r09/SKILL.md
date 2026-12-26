---
name: multi-select-ol01-r09
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Based on R09):**
- **Sections `a` and `b`** are included in all cases observed. These likely correspond to **basic role information** (position, start date) and **contact details**, which are always required.
- **Section `d`** (handover method/date) is included when `company_equipment` is **true** (equipment issued). This suggests equipment-related setup details are conditionally required.
- **Section `e`** (relocation contact/deadline) is included when both `cross_city_move` and `support_requested` are **true**. This aligns with the need for relocation assistance in such cases.

**Excluded Possibilities (Evidence Rules Out):**
- Sections unrelated to **relocation support**, **equipment issuance**, or **basic role/contact info** (e.g., training schedules, remote work details) are not included here. However, this does not rule out their inclusion in other scenarios (e.g., if `cohort_training` were true).

**Unresolved Alternatives:**
- The policy allows sections to depend on **up to two attributes**. For example, `section d` might also depend on `normally_remote` (false here), but this case does not test that.
- Other sections (e.g., training, benefits) are not tested here. The reference data includes a `benefit_name` field, but it is not used in this draft, leaving their inclusion rules unresolved.

**Caveat:**  
A single example cannot establish universal rules. For instance, `section d` might also be required under other conditions (e.g., `normally_remote`), and `section e` might be required even without `support_requested` if `cross_city_move` is true. Further data is needed to confirm these patterns.
