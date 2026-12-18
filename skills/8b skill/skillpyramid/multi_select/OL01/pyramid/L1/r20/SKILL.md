---
name: multi-select-ol01-r20
description: |
  Provisional Skill: Onboarding Section Selection Rules with Appointment Reuse
---

**Provisional Skill: Onboarding Section Selection Rules**  
Based on the trajectory (R20), the following rules are supported:  

1. **Mandatory Sections**:  
   [reuse skill: appointment-scheduling | when: always required for onboarding | provides: initial appointment scheduling]  
   - **b (Onboarding contact)**: Always required.  
   - **c (Training schedule)**: Required if `cohort_training` is true.  
   - **f (Remote access)**: Required if `normally_remote` is true.  

2. **Conditional Sections**:  
   - **x (Referral award)**: Added despite no explicit policy link. May depend on untested criteria (e.g., role-specific benefits).  
   - **y (Anniversary benefit)**: Added without clear policy justification. Could be a default or untested rule.  

3. **Excluded Section**:  
   - **e (Relocation support)**: Not added despite `support_requested` being true. Evidence rules it out due to `cross_city_move` being false (employee stays in the same city).  

**Unresolved Alternatives**:  
- The inclusion of **x** and **y** lacks explicit policy linkage to the facts. These could depend on untested rules (e.g., role-based benefits, company-wide defaults).  
- **e** is excluded due to `cross_city_move` being false, but the request for relocation support might suggest a policy gap.  

**Trajectory Evidence**:  
- Steps 1–6 added sections **a, b, c, f, x, y** (rewarded).  
- Submission succeeded, confirming these sections are required for the given conditions.
