---
name: dependency-r09-r06
description: |
  Mapping Requires Indexing, Dictionary, and Group Expansion
---

### Skill: Mapping Requires Indexing, Dictionary, and Group Expansion  

**Purpose**  
Produce `mapped_rows` by expanding the required group via `expand-group`, then applying indexing, dictionary attachment, and mapping steps.  

**When to Use**  
When the deliverable requires assigning reporting lines to source accounts (`mapped_rows`) and the worksheet contains `source_rows`. Assumes the group (store, period, or account) is not already expanded.  

**Inputs / Expected Context**  
- `source_rows` for mapping  
- Worksheet lacks `account_expanded`, `period_expanded`, or `store_expanded` (depending on target group)  
- No pre-existing `account_index` or `dictionary_attached`  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group]  
2. `index_accounts` to build `account_index`  
3. `load_dictionary` to attach the account dictionary  
4. `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`  

**Verification**  
- Confirm `mapped_rows` is generated after successful group expansion, indexing, and dictionary attachment  
- Validate that `inspect` confirms the group is expanded before proceeding  

**Constraints / Guardrails**  
- Requires explicit group expansion via `expand-group` before indexing  
- Fails if `account_index` or `dictionary_attached` is missing  
- Cannot skip group expansion if the worksheet lacks the expanded group  

**Output**  
- `mapped_rows` with reporting lines assigned to source accounts
