---
name: multi-select-ol02-r19
description: |
  Delegates section inclusion logic to the canonical `section-inclusion-rules` skill for consistent attribute-based section requirements
---

# Section Inclusion Delegate  

## Purpose  
Delegates section inclusion logic to the canonical `section-inclusion-rules` skill, ensuring consistent application of attribute-based section requirements.  

## When to Use  
Triggered when determining onboarding letter sections based on employee attributes. This skill delegates to the shared rules skill for policy enforcement.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  
- `benefit_name`: String value for benefit sections  

## Workflow  
[reuse skill: section-inclusion-rules | when: attribute-based section inclusion | provides: standardized section requirements]  
1. Execute the shared section inclusion rules from `section-inclusion-rules`  
2. Return the resulting section list with verified attribute conditions  

## Verification  
- Confirm delegation to `section-inclusion-rules` is properly formatted  
- Validate output matches the shared skill's documented requirements  
- Ensure no duplicate sections are included  

## Constraints / Guardrails  
- Must use the exact reuse reference format  
- Cannot modify the shared skill's logic  
- Only applicable when attribute conditions are evaluated  

## Output  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
