---
name: multi-select-ol01-r10
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Inclusion Rules**  
- **Section e (Relocation Details)** is required when `cross_city_move` is **true** and `support_requested` is **true** (observed in trajectory R10).  
- **Section f (Access Slot)** is required when `normally_remote` is **true** (observed in trajectory R10).  
- **Sections a (Position/Start Date) and b (Contact Info)** are always required, as they were included regardless of flag states.  

**Excluded Possibilities**  
- Sections for **cohort training** (e.g., training session details) are **not required** when `cohort_training` is **false** (trajectory R10).  
- Sections for **company equipment** are **not required** when `company_equipment` is **false** (trajectory R10).  

**Unresolved Alternatives**  
- The policy allows sections to depend on **at most two attributes**. No evidence confirms whether sections like `a` or `b` depend on other flags (e.g., `normally_remote`).  
- Trajectory R10 does not test cases where `cross_city_move` is true but `support_requested` is false, or vice versa.  
- The role of `referral_code` or `benefit_name` in section inclusion remains untested.  

**Caveat**  
A single example cannot establish universal rules. These observations apply to trajectory R10’s conditions but may not generalize without further testing.
