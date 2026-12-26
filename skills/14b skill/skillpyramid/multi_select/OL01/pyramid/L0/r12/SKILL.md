---
name: multi-select-ol01-r12
description: |
  Provisional Skill
---

### Provisional Skill

**Rule 1: Add "d" (Equipment handover) if `company_equipment` is true.**  
- **Observation**: In this case, `company_equipment` is true (equipment is issued). The draft did not include "d," which was likely required. This omission caused task failure.  
- **Evidence**: The reward for "d" was not observed, but the task failed, indicating "d" was required.  

**Rule 2: Add "e" (Relocation support) if `cross_city_move` and `support_requested` are both true.**  
- **Observation**: Both conditions are true, and "e" was added (rewarded 0, but inclusion was correct).  

**Rule 3: Avoid adding "x" (Referral award) or "y" (Anniversary benefit) unless explicitly linked to facts.**  
- **Observation**: No facts mention referrals or anniversaries. Adding "x" and "y" was untested and likely incorrect.  

**Rule 4: Do not assume "c" (Training schedule) is required unless `cohort_training` explicitly mandates it.**  
- **Observation**: `cohort_training` is true, but "c" was added without a reward, suggesting it was unneeded.  

**Unresolved Alternatives**:  
- The inclusion of "f" (Remote access) was rewarded, but `normally_remote` is false. This may depend on policy nuances not captured by facts.  

**Cited Trajectory**:  
- Trajectory R12: Missing "d" (equipment handover) caused task failure despite adding "e" (relocation support). Unneeded sections "x," "y," and possibly "c" were included.  

**Conclusion**: Prioritize sections directly tied to factual conditions (e.g., "d" for equipment, "e" for relocation). Avoid sections without explicit policy linkage.
