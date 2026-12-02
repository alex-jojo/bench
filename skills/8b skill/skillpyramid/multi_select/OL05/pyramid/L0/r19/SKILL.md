---
name: multi-select-ol05-r19
description: |
  Provisional Skill: Section Inclusion Rules Based on Flags
---

### Provisional Skill: Section Inclusion Rules Based on Flags

**Supported Rules:**  
1. **Section "a" (Position & Start Date):** Always required.  
   - *Evidence:* Included in the draft, and the first write was rewarded.  
   - *Unresolved:* Duplicate section "a" was appended, but the policy allows only one instance.  

2. **Section "b" (Contact Info):** Always required.  
   - *Evidence:* Included and rewarded.  

3. **Section "c" (Training):** Required if `cohort_training` is true.  
   - *Evidence:* `cohort_training` is true, and section "c" was included.  

4. **Section "f" (Access Slot):** Required if `normally_remote` is true.  
   - *Evidence:* `normally_remote` is true, and section "f" was included.  

**Excluded Possibilities:**  
- **Sections "d" or "e" (Relocation/Handover):** Not included despite `cross_city_move` being true.  
  - *Evidence:* The draft lacks these sections, and the task failed.  
  - *Rule Out:* The policy may require relocation-related sections (e.g., "d" or "e") when `cross_city_move` is true.  

**Unresolved Alternatives:**  
- **Missing Sections:** The task failed due to incomplete sections (e.g., "d" or "e") rather than duplicate "a."  
- **Duplicate "a":** The second write of section "a" was invalid but did not directly cause the task failure.  

**Citation:**  
- Trajectory ID: R19.  
- Observations: Duplicate "a" (reward 0), missing relocation sections (task_success false).
