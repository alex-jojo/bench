---
name: multi-select-ol09-r04
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:**  
- **Include "d" (Equipment handover)** when `company_equipment` is **true** (as in this case).  
- **Include "c" (Training schedule)** when `cohort_training` is **true** (as in this case).  
- **Include "a" (Appointment)** and **"b" (Onboarding contact)** for all new hires, as these are foundational to onboarding.  

**Exclusions:**  
- **Exclude "e" (Relocation support)** when `support_requested` is **false** (as in this case).  
- **Exclude "y" (Anniversary benefit)** unless explicitly tied to a milestone not mentioned here.  

**Unresolved Alternatives:**  
- The policy does not clarify whether `normally_remote` affects **"f" (Remote access)** or **"d" (Equipment handover)**.  
- The inclusion of **"y" (Anniversary benefit)** in the draft was unrewarded, suggesting it is not required here, but the policy does not explicitly rule it out.  

**Evidence:**  
- Trajectory `R04` failed because **"d"** was omitted despite `company_equipment` being **true**.  
- **"c"** was added but unrewarded, but it aligns with `cohort_training` being **true**.  
- **"y"** was added but not required, indicating it is not universally mandatory.  

**Applicability:**  
This rule applies to onboarding workflows where `company_equipment` and `cohort_training` are explicitly stated. Alternative explanations (e.g., "y" being optional) remain valid unless policy explicitly mandates them.
