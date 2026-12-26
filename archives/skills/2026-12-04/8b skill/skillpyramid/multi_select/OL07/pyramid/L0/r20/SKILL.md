---
name: multi-select-ol07-r20
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Supported Rules**  
1. **Sections a and b are always required**:  
   - **Evidence**: In the successful trajectory (R20), sections `a` (position/start date) and `b` (contact details) were included regardless of other flags. These sections are consistently required across all cases, as they contain foundational employee information.  
   - **Applicability**: These sections are always included, as their fields (position, start date, contact name, email) are critical for onboarding and are not conditional on any of the five attributes.  

2. **Section e is required if `support_requested` is true**:  
   - **Evidence**: The employee requested relocation support (`support_requested: true`), and section `e` (relocation contact/deadline) was included. This aligns with the policy that sections are required based on at most two attributes.  
   - **Applicability**: Section `e` is triggered by `support_requested: true`, even if `cross_city_move: false`. This suggests the policy prioritizes relocation support requests over geographic movement status.  

**Unresolved Alternatives**  
- **Section d (equipment/handover details)**:  
  - **Untested possibility**: Section `d` might be required if `company_equipment: true` or `cross_city_move: true`. However, in this case, `company_equipment: true` and `cross_city_move: false` did not result in section `d` being included.  
  - **Evidence rules out**: The absence of section `d` in the final draft (despite `company_equipment: true`) suggests it is not required in this configuration. Further testing would be needed to determine if `cross_city_move: true` or other combinations trigger it.  

**Key Constraints**  
- A single example (R20) cannot establish an "always" or "never" rule. For instance, section `e` might also depend on `cross_city_move: true`, but this remains untested.  
- The policy allows sections to depend on up to two attributes, but the current evidence only confirms rules for sections `a`, `b`, and `e`.  

**Citation**  
- Trajectory ID: R20  
- Observations: Sections `a`, `b`, and `e` were included with correct fields, leading to `task_success: true`. Section `d` was omitted despite `company_equipment: true`.
