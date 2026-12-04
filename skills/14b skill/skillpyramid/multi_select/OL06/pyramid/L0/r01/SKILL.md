---
name: multi-select-ol06-r01
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Established Inclusions (Evidence):**  
- **Section a** (position, start_date) is required regardless of flags (always included).  
- **Section b** (contact_name, contact_email) is required regardless of flags (always included).  
- **Section d** (handover_method, handover_date) is required when `company_equipment` is **true**.  
- **Section e** (relocation_contact, relocation_deadline) is required when **either** `cross_city_move` or `support_requested` is **true**.  
- **Section f** (access_slot) is required when an access slot is provided in the work order (untested if conditional on other flags).  

**Unresolved Alternatives:**  
- **Section c** (training_session, training_date) is not included here despite `cohort_training` being **true**. This may indicate it is conditionally required (e.g., only if `normally_remote` is **false**), but no evidence confirms this.  
- **Section g** (referral_code, benefit_name) is not included, but it is unclear whether it is conditionally required (e.g., only if `normally_remote` is **true**).  

**Excluded Possibilities:**  
- **Section h** (equipment details) is not required in this case, as `company_equipment` is **true** but no such section was written. This suggests it may not be part of the catalog or is handled by another section (e.g., **d**).  

**Caveats:**  
- A single example cannot confirm universal rules (e.g., **a** and **b** may still be conditional in other cases).  
- The inclusion of **e** when both `cross_city_move` and `support_requested` are **true** suggests redundancy is allowed, but the policy may prioritize either condition alone.  

**Trajectory Evidence:**  
- **R01** includes sections **a, b, d, e, f** with `company_equipment: true`, `cross_city_move: true`, `support_requested: true`.  
- **No conflicting sections** were written, and **task_success: true** confirms correctness for this configuration.
