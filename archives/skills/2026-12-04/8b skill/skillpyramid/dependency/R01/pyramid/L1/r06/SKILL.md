---
name: dependency-r01-r06
description: |
  Provisional Skill: Mapping Requires Indexing and Dictionary Attachment with Group Expansion
---

### Provisional Skill: Mapping Requires Indexing and Dictionary Attachment with Group Expansion

**Purpose**  
Perform mapping of source accounts to reporting lines, requiring prior completion of indexing and dictionary attachment. Integrates group expansion via a reusable atomic skill.

**When to Use**  
Use this skill when the deliverable requires `mapped_rows` as the output, with group expansion (period, store, or account) already materialized. It abstracts the shared group expansion step into a reusable skill.

**Inputs / Expected Context**  
- The worksheet must contain the supplier's batch (`base_worksheet`).  
- The group to expand (period, store, or account) must be explicitly specified.  
- `index_accounts` and `load_dictionary` must be completed before `map_lines`.  

**Workflow**  
1. **Expand Group**: [reuse skill: expand-group-publish | when: expand group | provides: expanded group]  
2. **Index Accounts**: Apply `index_accounts` to generate `account_index`.  
3. **Load Dictionary**: Attach the account dictionary using `load_dictionary`.  
4. **Map Lines**: Execute `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
5. **Publish**: Submit the worksheet for delivery once `mapped_rows` is complete.  

**Verification**  
- Confirm the specified group is expanded (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) in `available_outputs`.  
- Validate that `mapped_rows` is generated and publication succeeds with `task_success`: `true` and `publication_accepted`: `true`.  

**Constraints / Guardrails**  
- **Group Specificity**: Only `period`, `store`, or `account` groups are supported via the `expand-group-publish` skill.  
- **No Redundancy**: Ensure the group is not already expanded to avoid redundant operations.  
- **Prerequisite Check**: `index_accounts` and `load_dictionary` must precede `map_lines`.  

**Output**  
- The expanded group key (e.g., `period_expanded`, `store_expanded`, or `account_expanded`) is available in `available_outputs`.  
- The `mapped_rows` output is generated and published, fulfilling the deliverable.
