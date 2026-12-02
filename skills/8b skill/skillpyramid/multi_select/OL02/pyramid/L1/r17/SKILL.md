---
name: multi-select-ol02-r17
description: |
  Onboarding Letter Section Inclusion with Reuse
---

### Provisional Skill: Onboarding Letter Section Inclusion with Reuse  

**Supported Rules:**  
[reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]  

**Applicability:**  
- Delegates to the canonical `section-inclusion-rules` skill for section inclusion decisions.  
- Retains observed behavior from trajectory R17 (sections a, b, d, e, f included when `cross_city_move=true`, `support_requested=true`, `normally_remote=true`).  
- Excludes sections not governed by the shared logic (e.g., section c) due to untested conditions.  

**Evidence Cited:**  
- Trajectory R17 aligns with the referenced skill's rules for sections a, b, d, e, and f.  
- The reuse ensures consistency with the broader policy of including sections based on up to two attributes.  

## Inputs / Expected Context  
- `cross_city_move`: Boolean indicating cross-city relocation  
- `support_requested`: Boolean indicating relocation support request  
- `normally_remote`: Boolean indicating remote work status  
- `cohort_training`: Boolean indicating training participation  
- `company_equipment`: Boolean indicating equipment provision  
- `benefit_name`: String value for benefit sections  

## Workflow  
1. [reuse skill: section-inclusion-rules | when: determining section inclusion | provides: atomic section inclusion logic]  

## Verification  
- Confirm all required sections are present  
- Validate no duplicate sections exist  
- Check fields match reference data when included  

## Constraints / Guardrails  
- Sections must be written exactly once  
- Inclusion depends on up to two attributes per section  
- Always include sections `a` and `b` regardless of attributes  

## Output  
- List of required sections with correct field values  
- No duplicate sections  
- All included sections meet policy conditions
