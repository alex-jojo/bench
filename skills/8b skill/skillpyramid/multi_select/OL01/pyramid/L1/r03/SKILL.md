---
name: multi-select-ol01-r03
description: |
  Onboarding work order with mandatory appointment scheduling using reused appointment-scheduling skill
---

**Skill:**  
[reuse skill: appointment-scheduling | when: appointment required | provides: mandatory section a]  
Add **section b ("Onboarding contact")** as mandatory. Add **section f ("Remote access")** if **company_equipment** is true. Include **section x ("Referral award")** when **support_requested** is true. **Section y ("Anniversary benefit")** is added as a standard component regardless of other conditions.  

**Observations:**  
- **Section a** is now handled by the reusable appointment-scheduling skill, ensuring consistent mandatory inclusion.  
- **Sections b, f, x, y** maintain their original dependencies and inclusion rules.  

**Unresolved Alternatives:**  
- **Section e ("Relocation support")** exclusion remains unaddressed but is not definitively ruled out by policy.  

**Citation:**  
Trajectory R03: Successfully used the shared appointment section through reuse, maintaining all other original conditions and rewards.
