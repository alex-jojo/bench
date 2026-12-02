---
name: multi-select-ol06-r12
description: |
  **Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**
---

**Provisional Skill: Onboarding Letter Sections Based on Employee Attributes**  
The trajectory establishes that **cross_city_move = true** and **normally_remote = true** require specific sections:  
- **Section a** (position, start date) is included due to **normally_remote** (employee works remotely).  
- **Section e** (relocation contact, deadline) is included due to **cross_city_move** (employee is moving).  
- **Section b** (contact name, email) is included as a general requirement, though not directly tied to attributes.  
- **Section f** (access slot) is included, possibly linked to the move (cross_city_move).  

**Rules Supported by Evidence**:  
1. **cross_city_move = true** → **Section e** (relocation contact/relocation_deadline) is required.  
2. **normally_remote = true** → **Section a** (position/start_date) is required.  
3. **contact_name** and **contact_email** (Section b) are always required, regardless of attributes.  

**Rules Excluded by Evidence**:  
- **cohort_training = false** → **Section c** (training details) is not included, as training is not required.  
- **support_requested = false** → **Section d** (relocation support) is not included, as support is not requested.  

**Unresolved Alternatives**:  
- **Section g** (benefit_name) is present in the reference but not included in the draft. Its inclusion depends on untested attributes (e.g., benefit eligibility).  
- **Section h** (handover_method) is in the reference but not included, possibly because it is not required for this employee’s attributes.  

**Key Uncertainty**:  
The inclusion of **Section f** (access_slot) is tied to the move (cross_city_move), but this is not explicitly stated in the policy. Alternative explanations could involve the employee’s start date or remote work status.  

**Trajectory ID**: R12, Step 5 (submit).  
**Observation**: All required sections (a, b, e, f) are correctly included with valid fields.
