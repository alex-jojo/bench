---
name: multi-select-ol01-r04
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Observed Rules (Established by Trajectory R04):**
1. **Section `a` (Position & Start Date)** is always required, regardless of flags.  
   - *Evidence*: Correctly included in R04 with reward=1. No flag conditions override this.

2. **Section `b` (Contact Info)** is required when `support_requested` is true.  
   - *Evidence*: Included in R04 (`support_requested`=true) with reward=1. Excluded if `support_requested`=false.

3. **Section `c` (Training Session & Date)** is required when `cohort_training` is true.  
   - *Evidence*: Included in R04 (`cohort_training`=true) with reward=1. Excluded if `cohort_training`=false.

4. **Section `f` (Access Slot)** is *not* required when `normally_remote` is true.  
   - *Evidence*: Incorrectly included in R04 (`normally_remote`=true) with reward=0. The draft failed due to this invalid section.

**Untested Possibilities:**
- Whether **relocation-specific sections** (e.g., for `support_requested`=true) are required beyond Section `b`.  
- Whether **company_equipment** (false in R04) or **cross_city_move** (false in R04) flags trigger additional sections.

**Unresolved Alternatives:**
- The reference includes `relocation_contact` and `relocation_deadline`, but no section in R04 addressed these.  
- The failure in R04 might have been due to missing sections (e.g., relocation support) rather than the invalid Section `f`.  

**Conclusion:**  
Include Sections `a`, `b`, and `c` based on the above rules. Exclude Section `f` when `normally_remote`=true. Further evidence is needed to confirm if additional sections are required for `support_requested` or other flags.
