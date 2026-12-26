---
name: multi-select-ol02-r11
description: |
  Onboarding Letter Section Inclusion with Reuse of Atomic Rules
---

### Onboarding Letter Section Inclusion with Reuse of Atomic Rules  
**Purpose**  
Determines required onboarding letter sections by reusing atomic inclusion rules from `section-inclusion-rules`.  

**When to Use**  
Triggered when generating an onboarding letter and needing to determine which sections to include based on employee attributes.  

**Inputs / Expected Context**  
- `cross_city_move`: Boolean for cross-city relocation  
- `support_requested`: Boolean for relocation support request  
- `normally_remote`: Boolean for remote work status  
- `cohort_training`: Boolean for training participation  
- `company_equipment`: Boolean for equipment provision  
- `benefit_name`: String for benefit sections  

**Workflow**  
1. [reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic rules for section requirements based on employee attributes]  
2. Apply rules from `section-inclusion-rules` to identify required sections  
3. Write sections with correct field values as specified in the reference data  

**Verification**  
- Confirm all required sections are included exactly once  
- Validate fields match reference data for included sections  
- Ensure no duplicate sections are written  

**Constraints / Guardrails**  
- Must use atomic rules from `section-inclusion-rules`  
- Sections must be written exactly once per rule condition  
- Always include sections `a` (Position/Start Date) and `b` (Contact Info)  

**Output**  
- List of required sections with correct field values  
- No duplicate sections  
- Compliance with section inclusion policy based on employee attributes
