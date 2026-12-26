---
name: multi-select-ol07-r11
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Observed Rules from Trajectory R11:**

1. **Always Include Sections**  
   - **Sections a** (position, start_date) and **b** (contact details) are included regardless of flags.  
   - *Evidence*: These sections were written in the successful draft and no conditions in the work order contradict their inclusion.

2. **Conditional Inclusion Based on Flags**  
   - **Section c** (training details) is included if `cohort_training` is **true**.  
     - *Evidence*: `cohort_training: true` in the work order, and section c was written.  
   - **Section e** (relocation details) is included if both `cross_city_move` and `support_requested` are **true**.  
     - *Evidence*: Both flags are true, and section e was written.  
   - **Section f** (access slot) is included if `normally_remote` is **true**.  
     - *Evidence*: `normally_remote: true`, and section f was written.  

3. **Excluded Sections**  
   - **Section d** (equipment details) and **section g** (benefits) were not written.  
     - *Evidence*: `company_equipment: false` and `benefit_name` exists in the reference, but no section for benefits was included. This suggests equipment-related sections may be excluded when `company_equipment` is false, but benefits sections may be conditionally included or omitted based on other rules (untested here).  

**Unresolved Alternatives:**  
- The exclusion of section g (benefits) despite a `benefit_name` in the reference could indicate a missing rule (e.g., benefits are only included if a specific flag is true or if `normally_remote` is false). This remains untested in this case.  
- The interaction between `cross_city_move` and `support_requested` for section e is confirmed here, but whether either flag alone could trigger it is unresolved.  
- A single example cannot confirm whether sections like d or g are always excluded or conditionally included in other scenarios.  

**Applicability:**  
This skill applies to work orders where:  
- `cohort_training`, `cross_city_move`, `support_requested`, and `normally_remote` align with the observed conditions.  
- Other combinations of flags (e.g., `company_equipment: true`) may require additional sections not tested here.  

**Caveat:**  
Always verify against the reference sheet and policy for untested scenarios. This skill is provisional and derived from one successful episode.
