---
name: multi-select-ol08-r15
description: |
  Provisional Skill: Section Selection Based on Onboarding Facts
---

### Provisional Skill: Section Selection Based on Onboarding Facts

**Supported Rules:**  
1. **Relocation Support (e)** is required if `support_requested` is true (observed in this case).  
2. **Equipment Handover (d)** is required if `company_equipment` is true (observed here).  
3. **Training Schedule (c)** is required if `cohort_training` is true (observed here).  
4. **Remote Access (f)** is required if `normally_remote` is true (observed here).  
5. **Appointment (a)** is likely always required for onboarding (added in this case).  

**Excluded Possibilities:**  
- **Anniversary Benefit (y)** is unrelated to the provided facts (no evidence of anniversary relevance).  
- **Referral Award (x)** or **Onboarding Contact (b)** are not triggered by the given conditions.  

**Unresolved Alternatives:**  
- The policy does not clarify whether **Appointment (a)** is universally required or conditional.  
- The role of **Remote Access (f)** may depend on additional unobserved factors (e.g., IT setup).  

**Evidence from Trajectory R15:**  
- Correctly included: `e` (relocation support), `d` (equipment), `a` (appointment).  
- Missed: `c` (training schedule), `f` (remote access).  
- Incorrectly included: `y` (anniversary benefit, unrelated to facts).  

**Conclusion:**  
Always verify sections against explicit facts (`cohort_training`, `company_equipment`, etc.). Avoid assumptions about universal requirements (e.g., `a` may not always apply). Exclude sections with no factual basis (e.g., `y`).
