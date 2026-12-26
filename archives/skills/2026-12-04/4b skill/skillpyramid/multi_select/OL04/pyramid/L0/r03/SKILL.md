---
name: multi-select-ol04-r03
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The onboarding letter must include each required catalog section exactly once with all fields correctly populated. Duplicates or unneeded sections invalidate the draft, even if fields are correct.  

**Supported Rules:**  
1. **Section Inclusion:** Only required sections (determined by policy) are included. Section `a` (position/start_date) was included twice, violating the "exactly once" rule.  
2. **Field Accuracy:** Correct fields for required sections earn a reward for the first occurrence. The second inclusion of `a` (same fields) failed because it was a duplicate.  
3. **Policy Enforcement:** The reference sheet defines all sections, but their inclusion depends on attributes. For example, `e` (relocation) was included despite `cross_city_move` being false, suggesting unresolved alternatives.  

**Un-tested Possibility:**  
Whether section `a` (position/start_date) is always required, regardless of attributes. The trajectory includes it twice, but the policy allows it only once.  

**Evidence Rules Out:**  
- Section `a` cannot be duplicated.  
- Section `e` (relocation) is not required if `cross_city_move` is false, but it was included, indicating unresolved alternatives.  

**Unresolved Cases:**  
- The necessity of section `e` when `support_requested` is true but `cross_city_move` is false.  
- Whether `a` is required for all employees, even if `normally_remote` is false.  

**Trajectory ID:** R03, Observation ID: 4 (duplicate `a`), Final Draft (duplicate `a`).
