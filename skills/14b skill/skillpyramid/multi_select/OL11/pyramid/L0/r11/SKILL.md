---
name: multi-select-ol11-r11
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include "Relocation support" (e)** when **support_requested** is true.  
- **Include "Appointment" (a)** for any onboarding request (as the initial task explicitly mentions preparing a welcome letter).  

**Observations:**  
- In this case, **support_requested = true**, so **e** was correctly added.  
- **cross_city_move = false** (employee stays in the same city), which rules out **Relocation support** being mandatory due to cross-city logistics. However, the employee explicitly requested it, so **e** was justified.  
- **a** ("Appointment") was added and rewarded, suggesting it is a **required section** for all onboarding tasks, regardless of other conditions.  

**Unresolved Alternatives:**  
- **x** ("Referral award") and **y** ("Anniversary benefit") were added but are not directly supported by the given facts (no mention of referrals or anniversaries). Their inclusion may depend on **untested policy conditions** or **additional contextual rules** not reflected in the provided facts.  
- **d** ("Equipment handover") was not added, though **company_equipment = true**. This could indicate that **d** is not required when equipment is issued, or that the policy allows omission (e.g., if equipment is issued automatically without a formal handover step).  

**Evidence:**  
- **e** was rewarded and matches **support_requested = true** (trajectory ID R11, step 2).  
- **a** was rewarded, suggesting it is a **fixed requirement** (trajectory ID R11, step 1).  
- **x** and **y** were added but lack direct fact-based justification (trajectory ID R11, steps 3–4).  

**Conclusion:**  
Stick to **e** when **support_requested = true** and **a** for all onboarding tasks. Avoid assuming **x** or **y** unless explicitly indicated by other facts.
