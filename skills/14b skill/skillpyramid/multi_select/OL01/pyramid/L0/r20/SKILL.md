---
name: multi-select-ol01-r20
description: |
  Skill: Section Selection Based on Employee Onboarding Facts
---

### Skill: Section Selection Based on Employee Onboarding Facts

**Supported Rules:**
- **Always Include:** Sections `a` (Appointment), `b` (Onboarding contact), `c` (Training schedule), and `f` (Remote access) are added when the employee has a start date (implied by the request), requires onboarding contact, attends cohort training, and works remotely.  
- **Conditional Inclusion:** Sections `x` (Referral award) and `y` (Anniversary benefit) are included in this case, though their connection to the facts (e.g., no mention of referrals or anniversaries) remains unexplained. They may be part of a fixed policy requiring them regardless of specific conditions.  

**Evidence for Exclusion:**
- **Section `d` (Equipment handover):** Not added despite `company_equipment` being true. The evidence rules out its necessity here, though this contradicts expectations.  
- **Section `e` (Relocation support):** Not added despite `support_requested` being true. The evidence rules out its inclusion in this case, though the request explicitly mentions relocation support.  

**Unresolved Alternatives:**
- The inclusion of `x` and `y` may depend on unstated policy rules or fixed requirements not tied to the provided facts.  
- The exclusion of `d` and `e` despite their factual relevance suggests policy exceptions or misinterpretations of the conditions.  

**Trajectory Citations:**
- **Step 1–5:** Sections `a`, `b`, `c`, `f`, `x`, `y` were added and rewarded (observed in `steps`).  
- **Outcome:** Task success confirms these sections as valid for this instance.  

**Applicability:**  
This skill applies to onboarding workflows where cohort training, remote work, and equipment issuance are confirmed, but it does not generalize to cases requiring relocation support or equipment handover without further testing.
