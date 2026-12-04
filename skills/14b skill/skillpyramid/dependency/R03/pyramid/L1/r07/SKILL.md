---
name: dependency-r03-r07
description: |
  Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**
---

### Provisional Skill: **Index Accounts → Map Lines → Aggregate → Publish**

**Supported Rules & Applicability**  
- **Observations from Trajectory R07**:  
  - The required output `store_totals` depends on completing [reuse skill: index-accounts | when: account index needed | provides: account_index], `map_lines` (to assign reporting lines), and `aggregate` (to compute totals).  
  - The sequence [reuse skill: index-accounts | when: account index needed | provides: account_index] → `map_lines` → `aggregate` → `publish` achieved the deliverable with minimal calls (4/4 optimal).  
  - Intermediate outputs (`account_index`, `mapped_rows`, `store_totals`) were explicitly required for progression.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative orders (e.g., reordering expansions or using `inspect` earlier) are not ruled out by this trajectory.  
- **Evidence-Ruled-Out Cases**:  
  - Skipping [reuse skill: index-accounts | when: account index needed | provides: account_index] or `map_lines` would leave prerequisites unmet for `aggregate` (as seen in initial `missing_outputs`).  
  - Publishing before `store_totals` is generated would fail (trajectory ends with `publication_accepted` only after `aggregate`).  

**Preserved Alternatives**  
- Other workflows might achieve `store_totals` via different paths (e.g., if `source_rows` were preprocessed differently). This example does not confirm universal dependencies.  

**Cited Trajectory**: R07 (successful completion with 4 calls).
