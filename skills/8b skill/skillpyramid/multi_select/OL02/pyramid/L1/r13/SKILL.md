---
name: multi-select-ol02-r13
description: |
  Delegates onboarding letter section inclusion logic to canonical `section-inclusion-rules` skill
---

[reuse skill: section-inclusion-rules | when: determining onboarding letter sections based on employee attributes | provides: attribute-driven section requirements]  

### Provisional Skill: Onboarding Letter Section Inclusion Rules with Reuse  

**Purpose**  
Delegates section inclusion logic to the canonical `section-inclusion-rules` skill, ensuring consistent application of attribute-based section requirements.  

**When to Use**  
Triggered when determining onboarding letter sections based on employee attributes, leveraging the shared atomic capability defined in `section-inclusion-rules`.  

**Inputs / Expected Context**  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  
- `benefit_name`: String value for benefit sections  

**Workflow**  
1. Invoke `section-inclusion-rules` to determine required sections  
2. Ensure no duplicate sections are written  
3. Validate fields match reference data when included  

**Verification**  
- Confirm all required sections are present  
- Validate no duplicate sections exist  
- Check fields match reference data when included  

**Constraints / Guardrails**  
- Sections must be written exactly once  
- Inclusion depends on up to two attributes per section  
- Always include sections `a` and `b` regardless of attributes  

**Output**  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
