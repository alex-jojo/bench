---
name: multi-select-ol10-r04
description: |
  Provisional Skill for Onboarding Section Selection
---

### Provisional Skill for Onboarding Section Selection

**Supported Rules:**  
1. **Training Schedule (c)** is required when **cohort_training** is true.  
   - *Evidence:* The employee attends cohort training (fact: `cohort_training = true`).  
   - *Observation:* `add_section("c")` was rewarded in step 2.  

2. **Remote Access (f)** is required when **normally_remote** is true.  
   - *Evidence:* The employee usually works remotely (fact: `normally_remote = true`).  
   - *Unresolved:* The example did not include `f`, but this may be a missing required section.  

3. **Equipment Handover (d)** is *not* required when **company_equipment** is false.  
   - *Evidence:* The company does not issue equipment (fact: `company_equipment = false`).  
   - *Observation:* `add_section("d")` was rewarded in step 3, but this contradicts the evidence.  

4. **Referral Award (x)** and **Anniversary Benefit (y)** are *not* required by any fact.  
   - *Evidence:* No facts mention referrals or anniversaries.  
   - *Observation:* Both were incorrectly added (steps 4–5) and rewarded, but this violates the policy of basing decisions on facts.  

**Unresolved Alternatives:**  
- **Appointment (a)** was rewarded in step 1, but its applicability is unclear. The policy prohibits assuming requirements based on names (e.g., "Appointment" for a start date). This may be a false positive.  

**Conclusion:**  
Include `c` (Training Schedule) and `f` (Remote Access) based on confirmed facts. Exclude `d`, `x`, and `y`. Verify if `a` is required by policy, as its inclusion may be coincidental.  

**Trajectory IDs and Observations:**  
- `R04`: Incorrectly included `d`, `x`, and `y` despite no supporting facts.  
- Reward for `c` (step 2) and `a` (step 1) does not confirm their necessity, as a single example cannot establish always/never rules.
