---
name: multi-select-ol06-r20
description: |
  Skill: Onboarding Section Selection Based on Employee Attributes
---

### Skill: Onboarding Section Selection Based on Employee Attributes

**Supported Rules**  
1. **Appointment (a)** is required for all onboarding workflows.  
   - *Evidence*: Added in the trajectory (rewarded step).  
   - *Applicability*: Always required per policy.  

2. **Training Schedule (c)** is required if the employee attends cohort training.  
   - *Evidence*: `cohort_training` is true in the request, and section `c` was added.  
   - *Applicability*: Directly tied to the fact.  

3. **Equipment Handover (d)** is required regardless of `company_equipment`.  
   - *Evidence*: Added despite `company_equipment` being false.  
   - *Applicability*: Policy may mandate this as a standard onboarding step.  

4. **Remote Access (f)** is required even if `normally_remote` is false.  
   - *Evidence*: Added when `normally_remote` is false.  
   - *Applicability*: Policy may prioritize remote access for onboarding tasks.  

5. **Referral Award (x)** and **Anniversary Benefit (y)** are included by default.  
   - *Evidence*: Added without explicit conditions in the request.  
   - *Applicability*: May depend on untested policies (e.g., default benefits for all hires).  

**Unresolved Alternatives**  
- **Section d (Equipment Handover)**: Could depend on `company_equipment` being true, but evidence shows it was added when false.  
- **Section f (Remote Access)**: Could be excluded if `normally_remote` is false, but evidence shows it was included.  
- **Sections x and y**: May require specific conditions (e.g., tenure, referrals), but no evidence is provided.  

**Ruled Out**  
- **Relocation Support (e)** was not added, despite `support_requested` being true. This suggests the policy excludes it unless other conditions (e.g., cross-city move) are met.  

**Conclusion**  
The trajectory confirms sections `a`, `c`, `d`, `f`, `x`, and `y` are required under the given conditions. However, `d`, `f`, `x`, and `y` may depend on untested policies, and their inclusion cannot be generalized as always or never rules.
