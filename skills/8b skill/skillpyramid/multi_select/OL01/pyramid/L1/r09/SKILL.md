---
name: multi-select-ol01-r09
description: |
  Provisional Section Inclusion Rules with appointment scheduling delegation
---

**Skill: Provisional Section Inclusion Rules**  
Based on the trajectory (R09), the observations establish that:  
- **Required sections**: `e` (Relocation support) and `d` (Equipment handover) are mandated when `cross_city_move` is true and `company_equipment` is true, respectively. The initial draft omitted these, leading to task failure.  
- **Untested possibilities**: Section `a` (Appointment) and `c` (Training schedule) were added but their necessity is unresolved. While `a` might be standard for onboarding, `c` could be excluded since `cohort_training` is false.  
- **Excluded options**: Section `f` (Remote access) was added despite `normally_remote` being false, suggesting it may not apply here. Section `y` (Anniversary benefit) lacks clear policy linkage to the request.  

**Unresolved alternatives**:  
- Could `a` (Appointment) be required regardless of other factors?  
- Is `c` (Training schedule) conditional on other training types (e.g., non-cohort)?  
- Might `f` (Remote access) apply if equipment includes remote tools?  

**Citation**: Trajectory R09’s failed submission highlights missing `d` and `e`, while `a`, `c`, `f`, and `y` were rewarded but not definitively required.

[reuse skill: appointment-scheduling | when: onboarding workflow | provides: mandatory appointment scheduling]

## Workflow
1. [reuse skill: appointment-scheduling | when: onboarding workflow | provides: mandatory appointment scheduling]
2. Evaluate `cross_city_move` and `company_equipment` to determine if `e` (Relocation support) and `d` (Equipment handover) are required
3. Verify `cohort_training` status to decide if `c` (Training schedule) should be included
4. Check `normally_remote` status to assess potential need for `f` (Remote access)
5. Maintain exclusion of `y` (Anniversary benefit) due to lack of policy linkage
