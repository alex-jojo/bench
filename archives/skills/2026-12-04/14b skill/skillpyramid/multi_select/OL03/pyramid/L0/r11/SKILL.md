---
name: multi-select-ol03-r11
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions**  
- **Section `a` (Position & Start Date)** is required when the `position` and `start_date` fields are present in the work order. These fields are always included in the reference data, suggesting this section is **always required**.  
- **Section `b` (Contact Information)** is required when `contact_name` and `contact_email` are provided. These fields are consistently present in the reference data, implying this section is also **always required**.  
- **Section `f` (Access Slot)** is required when `normally_remote` is **true** and an `access_slot` is specified in the reference data. In this case, `normally_remote` was true, and the access slot was included, confirming this section is **required if `normally_remote` is true**.

**Excluded Possibilities**  
- **Relocation Support Sections** (e.g., relocation contact, deadlines) are **not required** when `support_requested` is **false**, even if `cross_city_move` is true. This is evidenced by the absence of such sections in the final draft despite `cross_city_move` being true.  
- **Training or Equipment Sections** (e.g., `training_session`, `company_equipment`) are **not required** when their corresponding flags (`cohort_training`, `company_equipment`) are **false**, as seen in this case.

**Unresolved Alternatives**  
- The policy does not clarify whether sections like `handover_method` or `referral_code` are conditionally required based on other attributes (e.g., `handover_method` might depend on `cross_city_move`). These remain untested in this episode.  
- The inclusion of **duplicate sections** or **conditional fields** (e.g., `benefit_name` when a benefit is offered) is not addressed in this trajectory and requires further testing.

**Cited Evidence**  
- Trajectory `R11` successfully included sections `a`, `b`, and `f` with correct fields.  
- Flags: `normally_remote` = true (triggering section `f`), `support_requested` = false (excluding relocation sections), `cohort_training` = false (excluding training sections).  

**Applicability**  
This skill applies to cases where `normally_remote` is true and `support_requested`/`cohort_training` are false. Alternative scenarios (e.g., `support_requested` = true, `company_equipment` = true) require further validation.
