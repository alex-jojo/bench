---
name: multi-select-ol01-r08
description: |
  Provisional Skill: Onboarding Section Selection Rules with Appointment Scheduling Reuse
---

### Provisional Skill: Onboarding Section Selection Rules

**Supported Rules:**  
1. **[reuse skill: appointment-scheduling | when: always | provides: mandatory onboarding appointment]**  
   - *Evidence:* Added first and rewarded, aligning with standard onboarding procedures.  
2. **Relocation Support (e):** Required if `support_requested` is true.  
   - *Evidence:* Not added, but the policy might prioritize "y" (Anniversary benefit) over "e" in this context.  
3. **Equipment Handover (d):** Required even if `company_equipment` is false.  
   - *Evidence:* Added and rewarded, suggesting a policy override or alternative trigger (e.g., remote work setup).  
4. **Training Schedule (c):** Required if `normally_remote` is true.  
   - *Evidence:* Added despite `cohort_training` being false, implying a rule linking remote work to training schedules.  

**Unresolved Alternatives:**  
- **Anniversary Benefit (y):** Added instead of "e," possibly due to a policy tie to the start date (2027-07-19), but this is untested.  
- **Equipment Handover (d):** Conflicts with `company_equipment` being false; the policy may allow "d" for remote setup, but this is unconfirmed.  
- **Training Schedule (c):** Added despite `cohort_training` being false, suggesting a rule requiring training for remote roles, but this is untested.  

**Excluded Possibility:**  
- **Relocation Support (e):** Not added, but the evidence does not rule out its necessity if `support_requested` is true.  

**Caveat:** This skill is provisional and applies only to the observed conditions. Alternative policies or exceptions may exist.
