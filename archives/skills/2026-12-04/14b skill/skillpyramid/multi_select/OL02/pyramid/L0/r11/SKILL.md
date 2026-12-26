---
name: multi-select-ol02-r11
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Observed Inclusions (Based on T29):**  
Sections **a, b, c, d, f** were written in the draft. These correspond to:  
- **Section a**: `position`, `start_date` (always required).  
- **Section b**: `contact_name`, `contact_email` (always required).  
- **Section c**: `training_session`, `training_date` (required when `cohort_training` is true).  
- **Section d**: `handover_method`, `handover_date` (possibly required for `company_equipment` or `cross_city_move`).  
- **Section f**: `access_slot` (required when `normally_remote` is true).  

**Exclusions:**  
- **Section e** (`benefit_name`) was not written, despite being present in the work order. This may indicate it is **not required** unless another attribute (e.g., `support_requested`) is true.  
- **Section g** (if exists) was not tested.  

**Unresolved Alternatives:**  
- The inclusion of **Section d** (handover details) may depend on `company_equipment` or `cross_city_move`, but evidence is inconclusive.  
- **Section e**’s absence might be due to `support_requested` being false, but this is not explicitly confirmed.  

**Rules Established:**  
- **Always required**: Sections a, b.  
- **Conditionally required**:  
  - Section c if `cohort_training` is true.  
  - Section f if `normally_remote` is true.  
- **Possibly conditionally required**: Section d (depends on `company_equipment` or `cross_city_move`).  

**Evidence:**  
- T29’s draft included sections a–f (except e) with correct fields, but task_success was false due to a duplicate section a. This confirms that **duplicate sections are invalid**.  
- Section e was not written, suggesting it is **not required** when `support_requested` is false (as in T29).  

**Untested Possibilities:**  
- Whether Section d is required for `cross_city_move` (true in T29) but not for `company_equipment` (true in T29).  
- Whether Section e is required for `benefit_name` regardless of other flags.  

**Note:** A single episode cannot confirm "always" or "never" rules. Alternative explanations (e.g., Section d’s inclusion being unrelated to flags) remain possible.
