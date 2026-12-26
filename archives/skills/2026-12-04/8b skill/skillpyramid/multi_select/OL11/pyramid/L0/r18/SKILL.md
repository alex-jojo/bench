---
name: multi-select-ol11-r18
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules  

**Supported Rules:**  
1. **Always Required:**  
   - Sections **a** (position, start_date) and **b** (contact_name, contact_email) are always included, regardless of attributes.  
   - *Evidence:* Both sections were written in the successful trajectory (R18) and are critical for basic onboarding details.  

2. **Conditional on `support_requested`:**  
   - Section **d** (handover_method, handover_date) is required **if** `support_requested` is true.  
   - *Evidence:* In R18, `support_requested` is true, and section **d** was included.  

3. **Conditional on `normally_remote`:**  
   - Section **f** (access_slot) is required **if** `normally_remote` is false.  
   - *Evidence:* In R18, `normally_remote` is false, and section **f** was included.  

**Unresolved Alternatives:**  
- **Section **c** (training details):** The policy may require it if `cohort_training` is true (as in R18), but it was omitted in the successful trajectory. This could indicate an untested possibility or a rule that depends on additional attributes (e.g., `company_equipment`).  
- **Section **e** (relocation details):** Not included in R18 despite `support_requested` being true. This may suggest it is only required if `cross_city_move` is true, which is false here.  

**Excluded Possibilities:**  
- Section **g** (benefit_name) was not included, and the evidence does not support its inclusion in this case.  

**Caveats:**  
- This skill is derived from a single successful episode (R18) and cannot establish universal rules. For example, section **f**’s inclusion might depend on other factors (e.g., start_date) not explicitly tied to the attributes.  
- The policy may allow for additional sections under untested conditions (e.g., `company_equipment` being true).  

**Citation:**  
- Trajectory R18: `support_requested` = true, `normally_remote` = false, and sections **a**, **b**, **d**, **f** were included.  
- No evidence rules out alternative rules for sections **c** or **e**.
