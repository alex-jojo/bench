---
name: multi-select-ol02-r14
description: |
  Generates onboarding letter sections by delegating inclusion logic to shared atomic rules
---

# Multi-Select OL02 R14  

## Purpose  
Generates onboarding letter sections by reusing atomic inclusion rules for employee attributes.  

## When to Use  
Triggered when generating onboarding letters with conditional section requirements based on employee attributes.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  
- `benefit_name`: String value for benefit sections  

## Workflow  
[reuse skill: section-inclusion-rules | when: attribute-based section requirements | provides: validated section inclusion]  
1. Execute shared section inclusion rules to determine required sections  
2. Write sections with correct field values as specified in reference data  
3. Ensure no duplicate sections in the draft  

## Verification  
- Confirm sections are included exactly once per policy  
- Validate fields match reference data when included  
- Ensure no duplicate sections in the draft  

## Constraints / Guardrails  
- Must use shared section inclusion rules  
- Cannot reimplement conditional logic locally  
- Preserves all policy conditions from source skills  

## Output  
- Onboarding letter sections with correct field values  
- No duplicate sections  
- Compliant with inclusion rules
