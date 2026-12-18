---
name: dependency-r01-r14
description: |
  Avoid redundant indexing when `account_index` is already present via group expansion
---

### Avoid Redundant Indexing When `account_index` is Already Present

**Purpose**  
Prevent unnecessary reapplication of `index_accounts` when `account_index` exists, by ensuring prerequisite group expansions are completed first.

**When to Use**  
When `account_index` is in `starting_stock` or available via prior operations, and group expansion (e.g., `account_expanded`) is required before mapping or aggregation.

**Inputs / Expected Context**  
- `starting_stock` contains `account_index` or prior operations have generated it.  
- `available_outputs` may lack `account_expanded` or other required group expansions.  

**Workflow**  
1. **Check Redundancy**: Verify `account_index` exists in `starting_stock` or via prior operations (e.g., `inspect`).  
2. **Expand Account Group**:  
   [reuse skill: expand-group | when: account group | provides: expand account]  
3. **Validate Expansion**: Confirm `account_expanded` appears in `available_outputs` via `inspect`.  
4. **Proceed**: If only expansion is needed, publish. If further processing (e.g., `map_lines`) is required, continue.  

**Verification**  
Ensure `account_expanded` is present in `available_outputs` and `index_accounts` is not reapplied.  

**Constraints / Guardrails**  
- **No Redundancy**: Reapplying `index_accounts` when `account_index` exists voids the candidate.  
- **Prerequisite Expansion**: `account_expanded` must be generated before `map_lines` or `aggregate`.  
- **Single Use**: `expand-group` for account group is idempotent; reapplying it on an existing `account_expanded` voids the candidate.  

**Output**  
- `account_expanded` if expansion is needed.  
- Preservation of `account_index` if it already exists.
