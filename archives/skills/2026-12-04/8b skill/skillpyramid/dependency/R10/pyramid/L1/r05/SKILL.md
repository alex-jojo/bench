---
name: dependency-r10-r05
description: |
  Produce mapped_rows for reporting-line detail using reusable group expansion
---

### Provisional Skill: Mapping with Account Index and Expansion  
**Purpose**  
Produce `mapped_rows` for reporting-line detail by leveraging a reusable group expansion operation.  

**When to Use**  
- When mapping requires account-level expansion and indexing.  
- When `index_accounts` and `expand_account` are prerequisites for `map_lines`.  

**Inputs / Expected Context**  
- `dictionary_attached` for account expansion.  
- Pre-existing `period_expanded` and `store_expanded` from `starting_stock` may reduce required operations.  

**Workflow**  
1. Execute `index_accounts` to create `account_index`.  
2. [reuse skill: expand-group | when: expand_account | provides: account expansion]  
3. Apply `map_lines` to generate `mapped_rows`.  
4. Publish once `mapped_rows` is available.  

**Verification**  
- Confirm `account_expanded` (via `expand-group`) is in `available_outputs`.  
- Ensure `mapped_rows` is produced and publication succeeds.  

**Constraints / Guardrails**  
- Irreversible: Applying `expand-group` after candidate voiding fails.  
- Requires `account_expanded` to be the outermost remaining group.  
- Excludes aggregated outputs (`store_totals`) and bypasses mapping prerequisites.  

**Output**  
- `mapped_rows` for reporting-line detail, leveraging reusable `expand-group` for account expansion.
