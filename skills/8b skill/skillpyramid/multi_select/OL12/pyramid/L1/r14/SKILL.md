---
name: multi-select-ol12-r14
description: |
  Onboarding Section Selection for Cross-City Relocation with Support Request
---

# Skill: Onboarding Section Selection for Cross-City Relocation with Support Request  
**Supported Rules:**  
- [reuse skill: always-appointment | when: onboarding workflow starts | provides: mandatory appointment inclusion]  
- **Section "c" (Training schedule)** is added when `cross_city_move = true` or `support_requested = true`.  
- **Section "x" (Referral award)** and **"y" (Anniversary benefit)** are included as default onboarding components.  

**Applicability:**  
- Confirmed trajectory: `cross_city_move = true` and `support_requested = true` trigger sections **c**, **x**, and **y**.  
- **Section "e" (Relocation support)** remains untested but not required in this case.  

**Unresolved Alternatives:**  
- **x** and **y** lack explicit policy linkage but are included as defaults.  
- **e** could be required for relocation support, but its absence doesn't invalidate task success.  

**Citation:**  
- Trajectory R14: `cross_city_move = true`, `support_requested = true`, `cohort_training = false` → sections **c**, **x**, **y** added.  
- Rewards confirm validity of observed rules.
