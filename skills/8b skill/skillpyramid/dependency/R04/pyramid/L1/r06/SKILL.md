---
name: dependency-r04-r06
description: |
  Map reporting lines to source postings by expanding account groups and leveraging shared group expansion capabilities.
---

### Provisional Skill: **Reporting-Line Mapping Dependency Chain with Group Expansion**

**Purpose**  
Map reporting lines to source postings by first expanding an account group, then indexing accounts, loading the dictionary, and mapping lines for publication.

**When to Use**  
- When the deliverable requires `mapped_rows` and the worksheet includes `source_rows` with an expandable account group.  
- When `account_expanded` is a prerequisite for `index_accounts`.  

**Inputs / Expected Context**  
- A worksheet containing `source_rows` and the base batch.  
- The `dictionary_attached` output for accurate line assignment.  
- An expandable account group (e.g., `account_expanded`) to enable indexing.  

**Workflow**  
1. **Expand the account group** using `[reuse skill: expand-group | when: account expansion needed | provides: account_expanded]`.  
2. **Index accounts** with `index_accounts` to generate `account_index`, linking postings to supplier keys.  
3. **Load the dictionary** with `load_dictionary` to attach the account dictionary.  
4. **Map lines** using `map_lines` to assign reporting lines to postings.  
5. **Publish** the worksheet once `mapped_rows` is confirmed.  

**Verification**  
- Confirm `account_expanded` is available before `index_accounts`.  
- Validate `mapped_rows` is generated and meets the deliverable criteria.  

**Constraints / Guardrails**  
- **Group expansion prerequisite**: Requires `account_expanded` to proceed with `index_accounts`.  
- **Irreversible failure**: Missing `account_expanded` or `dictionary_attached` voids the workflow.  
- **Single-step reuse**: The `expand-group` skill is atomic and cannot be combined with other steps.  

**Output**  
- The `mapped_rows` output directly satisfies the reporting-line detail deliverable.
