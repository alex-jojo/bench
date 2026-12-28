---
name: multi-select-ol06-r12
description: |
  **Provisional Skill: Onboarding Section Selection Based on Employee Attributes**
---

**Provisional Skill: Onboarding Section Selection Based on Employee Attributes**  
**Supported Rules:**  
- **Appointment (a):** Required for scheduling the welcome letter, as the employee’s start date is specified.  
- **Training schedule (c):** Applied despite cohort_training being false, as the policy may require training documentation for all new hires.  
- **Equipment handover (d):** Included despite company_equipment being false, possibly due to a policy requiring equipment-related steps regardless of issuance.  
- **Relocation support (e):** Added because cross_city_move is true, even though support_requested is false, indicating the policy mandates support for movers.  

**Unresolved Alternatives:**  
- **Referral award (x):** Untested possibility; the employee’s request does not mention referrals, but the policy may allow it as a general onboarding component.  

**Evidence-Ruled Out Cases:**  
- **Remote access (f):** Not included, as normally_remote is true, but the policy may not require remote access steps for this role.  
- **Anniversary benefit (y):** Not required, as the employee is new and the policy does not link it to onboarding.  

**Alternative Explanations:**  
- The inclusion of **d (Equipment handover)** may reflect a policy requiring all onboarding steps regardless of equipment status.  
- **x (Referral award)** could be a policy-driven addition, even if not explicitly tied to the employee’s attributes.  

**Conclusion:** The selected sections (a, c, d, e, x) align with the policy’s application of onboarding steps based on movement status, training, and general onboarding requirements, while untested possibilities like referral awards remain unresolved.
