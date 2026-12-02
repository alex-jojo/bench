---
name: dependency-r09-r15
description: |
  Resolve mapping failures by ensuring prerequisite group expansion before applying map_lines.
---

### Skill: Ensure Group Expansion Before Mapping  
**Rule**: Reuse the `expand-group` skill to expand the required group (store, period, or account) before applying `map_lines`. This ensures `source_rows` are available as a prerequisite, preventing candidate voids.  

**Applicability**: Valid when `map_lines` is called without confirmed `source_rows`. Requires `inspect` to verify the absence of expanded group outputs before applying `expand-group`.  

**Unresolved Cases**:  
- If the group expansion is not required, alternative workflows (e.g., `aggregate`) may suffice, but this rule applies only to group expansion tasks.  
- A failed `expand-group` (e.g., due to missing prerequisites) would void the candidate, but this is handled by the tool's constraints.  

**Cited Evidence**:  
- Trajectory R15 failed due to missing `source_rows`, aligning with the need for group expansion as a prerequisite.  
- `expand-group` successfully handles store/period/account expansions in R01–R03, validating its role in resolving this issue.  

**Workflow**:  
1. Use `[reuse skill: expand-group | when: group expansion needed | provides: expanded group output]` to expand the required group.  
2. Confirm expanded output via `inspect`.  
3. Proceed with `map_lines` once prerequisites are met.  

**Constraints**:  
- Only applicable to workflows requiring group expansion as a prerequisite for mapping.  
- Cannot bypass missing prerequisites; voids the candidate if `expand-group` fails.  

**Output**:  
- Resolved workflow with `source_rows` available for `map_lines`, avoiding candidate voids.
