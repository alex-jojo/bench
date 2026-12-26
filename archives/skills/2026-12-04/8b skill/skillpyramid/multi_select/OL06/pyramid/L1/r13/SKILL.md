---
name: multi-select-ol06-r13
description: |
  Manages section inclusion logic with core employee details reuse
---

# Section Inclusion Rules Based on Flags with Reuse  
## Purpose  
Applies conditional section inclusion rules while reusing core employee details  

## When to Use  
When preparing an onboarding letter with attribute-based section requirements  

## Inputs / Expected Context  
- `cohort_training`: Boolean for training participation  
- `company_equipment`: Boolean for equipment issuance  
- `cross_city_move`: Boolean for relocation status  
- `support_requested`: Boolean for relocation support needs  
- `normally_remote`: Boolean for remote work status  

## Workflow  
1. [reuse skill: core-employee-details | when: preparing onboarding letter | provides: core employee details]  
2. If `cross_city_move: false`, include section "d" (Handover Details)  
3. If `support_requested: true` or `cross_city_move: true`, include section "c" (Relocation Support)  
4. If `normally_remote: true`, include section "e" (Benefits) with remote-specific details  
5. Ensure all sections are included exactly once  

## Verification  
Confirm:  
- Sections a and b are delegated via reuse  
- Conditional sections (c, d, e) appear only when required  
- No duplicate sections in the draft  

## Constraints / Guardrails  
- Core sections (a/b) must always be included via reuse  
- Conditional sections follow strict attribute-based rules  
- No section may appear more than once  

## Output  
Onboarding letter with:  
- Mandatory core sections (a/b) from core-employee-details  
- Conditional sections (c/d/e) based on employee attributes
