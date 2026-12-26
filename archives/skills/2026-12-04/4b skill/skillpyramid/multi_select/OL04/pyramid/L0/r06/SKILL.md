---
name: multi-select-ol04-r06
description: |
  **Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**
---

**Provisional Skill: Onboarding Letter Section Inclusion Based on Work Order Flags**  
The observations establish that when `cross_city_move` is **true**, sections related to relocation (e.g., handover details, relocation contact) are **required**. However, the final draft in this trajectory omitted such sections (e.g., `d` for handover, `e` for relocation), leading to a `task_success` of **false**. This suggests that the policy mandates including these sections when `cross_city_move` is true, despite `support_requested` being **false**.  

**Rules Established**:  
- **Included**: Sections `a` (position/start_date), `b` (contact details), `f` (access slot), and `x` (referral code) are correctly added, earning rewards. These may be **always required** based on the reference data.  
- **Excluded**: Sections `d` (handover_method/date), `e` (relocation_contact/deadline), and `g` (benefit_name) are **not included**, despite `cross_city_move` and `normally_remote` being true. This rules out their inclusion as **always required** in this case.  

**Unresolved Alternatives**:  
- **Tested**: The policy requires sections based on flags (e.g., `cross_city_move` → handover/relocation).  
- **Untested**: Whether `normally_remote` (true) necessitates sections like `g` (benefit_name) is unresolved here. The reference data includes these fields, but the trajectory omitted them, leaving ambiguity about their conditional requirements.  

**Preserved Alternatives**:  
- The absence of `d`, `e`, and `g` could reflect a policy that only includes sections explicitly tied to `cross_city_move` (e.g., handover) but not `normally_remote` (e.g., benefits). Alternatively, the user may have misapplied the policy, missing sections that are **always required** regardless of flags.  

**Key Evidence**:  
- Trajectory ID: `R06`  
- Final draft missing `d`, `e`, `g` despite `cross_city_move` and `normally_remote` being true.  
- Reward for `x` (referral_code) was **0**, indicating incorrect inclusion (though `x` is in the reference).  

This trajectory highlights the need to strictly follow the policy’s conditional rules for section inclusion, ensuring all flags (e.g., `cross_city_move`, `normally_remote`) are accounted for in the final draft.
