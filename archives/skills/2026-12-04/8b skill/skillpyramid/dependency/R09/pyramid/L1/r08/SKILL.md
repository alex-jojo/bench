---
name: dependency-r09-r08
description: |
  Generate source rows by expanding account group using reusable expand-group skill
---

### Provisional Skill: Expand Account for Source Rows  
**Rule**: When `source_rows` is required and `account_index` and `dictionary_attached` are present, use `[reuse skill: expand-group | when: expand account group | provides: account_expanded]` to expand the account group. This produces `account_expanded` and indirectly enables `source_rows` via the expanded group state.  

**Applicability**: Valid only when `account_index` and `dictionary_attached` are already present. Requires confirmation via `inspect` that the account group is not already expanded.  

**Unresolved Cases**:  
- The `expand_account` tool is documented to produce `account_expanded`, but this skill assumes it indirectly enables `source_rows` through group expansion state. This dependency may require validation in other trajectories.  
- If the account group is already expanded, this rule would redundantly apply the tool, but the system would void the candidate as per tool constraints.  

**Cited Evidence**:  
- Trajectory R03 used `expand_account` to produce `account_expanded`, which was a prerequisite for `source_rows`.  
- The `inspect` step confirmed the absence of the expanded account group before applying `expand_account`, validating its necessity.  

**Note**: This skill delegates to `expand-group` for atomic reuse, preserving the original workflow's dependency on `account_index` and `dictionary_attached`.
