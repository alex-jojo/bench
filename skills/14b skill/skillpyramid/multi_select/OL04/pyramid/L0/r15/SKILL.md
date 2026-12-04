---
name: multi-select-ol04-r15
description: |
  Provisional Skill: Section Inclusion Based on Cohort Training and Position Details
---

### Provisional Skill: Section Inclusion Based on Cohort Training and Position Details

**Supported Rules:**
- **Section 'a' (Position & Start Date):** Always required. The presence of `position` and `start_date` in the work order (e.g., "Office Coordinator," "2027-10-11") necessitates inclusion of section 'a' regardless of other flags. This is confirmed by the successful draft in trajectory **R15**, where section 'a' was included without conditional dependencies.
- **Section 'c' (Training Details):** Required when `cohort_training` is **true**. In **R15**, `cohort_training: true` triggered the inclusion of section 'c' with fields `training_session` and `training_date`. This aligns with the policy that sections depend on attributes like `cohort_training`.

**Unresolved Alternatives:**
- **Section 'b' (Contact Information):** While included in **R15**, its inclusion may not strictly depend on the observed flags (e.g., `cross_city_move: true` or `support_requested: false`). Alternative explanations could involve universal requirements for contact details in onboarding letters, but this case does not confirm or refute conditional dependencies.

**Excluded Possibilities:**
- **Relocation Support Sections:** The absence of sections related to relocation (e.g., `relocation_contact`, `relocation_deadline`) in **R15** is consistent with `support_requested: false`. The evidence rules out the need for such sections in this case, though a single example cannot generalize to all scenarios where `support_requested` might be true.

**Caveat:**  
This trajectory does not test the inclusion of sections for `company_equipment` (false) or `normally_remote` (false). Alternative explanations for section 'b' and potential dependencies on other flags remain unresolved.
