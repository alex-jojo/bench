---
name: multi-select-ol10-r08
description: |
  Provisional Skill: Onboarding Letter Section Inclusion Rules
---

### Provisional Skill: Onboarding Letter Section Inclusion Rules

**Observed Inclusions (R08):**  
- **Section a** (position, start_date) is **always required**.  
- **Section b** (contact_name, contact_email) is **always required**.  
- **Section c** (training_session, training_date) is included when **cohort_training = true**.  
- **Section e** (relocation_contact, relocation_deadline) is included when **cross_city_move = true AND support_requested = true**.  
- **Section f** (access_slot) is included when **normally_remote = true**.  

**Evidence-Based Exclusions:**  
- **Section d** (referral_code, benefit_name) was not included in this episode. Since **company_equipment = false** and **normally_remote = true**, but no rule explicitly excludes section d, this remains **untested**.  
- **Section g** (handover_method, handover_date) was not included. The work order includes these fields, but their absence in the draft suggests they are **never required** under the current policy.  

**Unresolved Alternatives:**  
- The inclusion of **section f** (access_slot) when **normally_remote = true** is supported here, but it is **unclear** if this rule applies when **normally_remote = false**.  
- The requirement for **section e** (relocation info) depends on **cross_city_move AND support_requested** being true. If either flag is false, this rule’s applicability is **untested**.  

**Policy Constraints:**  
- A single example cannot confirm "always" or "never" rules.  
- Sections may depend on **up to two attributes** (e.g., cross_city_move + support_requested).  

**Citations:**  
- Trajectory R08 shows successful inclusion of sections a, b, c, e, f under the given flags.  
- Section g’s exclusion despite valid data suggests a potential "never required" rule, but this requires further testing.
