---
name: multi-select-ol01-r11
description: |
  Onboarding Section Selection Based on Employee Attributes with Appointment Scheduling Reuse
---

**Skill: Onboarding Section Selection Based on Employee Attributes**  
**Supported Rules:**  
1. **[reuse skill: appointment-scheduling | when: employee starts onboarding | provides: confirmed appointment]**  
2. **Onboarding Contact (b)**: Always required for onboarding processes.  
3. **Training Schedule (c)**: Mandatory when `cohort_training` is true.  
4. **Remote Access (f)**: Required if `normally_remote` is true (employee works remotely).  

**Excluded Sections:**  
- **Relocation Support (e)**: Ruled out because `cross_city_move` is false and `support_requested` is false.  
- **Anniversary Benefit (y)**: No evidence of an anniversary-related condition in the request.  

**Unresolved Alternatives:**  
- **Referral Award (x)**: Untested possibility; the policy does not specify conditions for its inclusion.  
- **Equipment Handover (d)**: Not included, but `company_equipment` is true. However, the policy may require it only if the employee is moving cities (which they are not), so its exclusion is unresolved.  

**Observations:**  
- The trajectory rewarded sections `a`, `b`, `c`, `f`, and `e`, but the final task failed, indicating `e` and `y` were incorrect.  
- `x` and `d` remain untested, with no evidence to confirm or deny their necessity.  

**Applicability:**  
This skill applies to cases where `cohort_training`, `normally_remote`, and onboarding basics (a, b) are explicitly stated. Sections like `e` and `y` depend on unverified conditions, while `x` and `d` require further policy clarification.
