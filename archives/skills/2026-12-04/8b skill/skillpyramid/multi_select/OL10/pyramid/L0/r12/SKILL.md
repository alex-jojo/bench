---
name: multi-select-ol10-r12
description: |
  Provisional Skill: Section Inclusion Rules Based on Employee Attributes
---

### Provisional Skill: Section Inclusion Rules Based on Employee Attributes

**Supported Rules:**
1. **Section a (Position & Start Date)** is always required.  
   - *Evidence:* Included in all successful episodes (e.g., trajectory R12).  
   - *Applicability:* No attribute dependency; always included.

2. **Section b (Contact Name & Email)** is always required.  
   - *Evidence:* Included in all successful episodes (e.g., trajectory R12).  
   - *Applicability:* No attribute dependency; always included.

3. **Section c (Training Session & Date)** is required if `cohort_training` is true.  
   - *Evidence:* Trajectory R12 includes section c because `cohort_training` is true.  
   - *Applicability:* Directly tied to `cohort_training`.

4. **Section e (Relocation Contact & Deadline)** is required if `cross_city_move` is true.  
   - *Evidence:* Trajectory R12 includes section e because `cross_city_move` is true.  
   - *Applicability:* Directly tied to `cross_city_move`.

**Unresolved Alternatives:**  
- **Section d (Relocation Support Details)** may be required if `support_requested` is true.  
  - *Untested Possibility:* Trajectory R12 excludes section d because `support_requested` is false. However, this does not confirm whether section d is never required (e.g., if `support_requested` is true).  
  - *Evidence Rules Out:* Section d is not included in R12, but this does not definitively rule out its necessity in other scenarios (e.g., if `support_requested` is true).  

**Key Limitations:**  
- The policy allows sections to depend on up to two attributes, but this skill only addresses dependencies on single attributes (e.g., `cohort_training` for section c).  
- Other sections (e.g., d) may depend on combinations of attributes, which are not tested in this instance.  

**Citation:**  
- Trajectory R12 confirms inclusion of sections a, b, c, and e under their respective attribute conditions.  
- The absence of section d in R12 does not establish a "never" rule for its inclusion.
