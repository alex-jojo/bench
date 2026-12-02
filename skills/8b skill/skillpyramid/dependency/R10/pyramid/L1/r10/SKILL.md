---
name: dependency-r10-r10
description: |
  Mapping Requires Prerequisites with Reused Group Expansion
---

### Mapping Requires Prerequisites  
**Purpose**  
Produce `mapped_rows` by sequentially expanding required groups, building an account index, and mapping lines.  

**When to Use**  
- When the deliverable requires `mapped_rows` with `store_expanded` and `dictionary_attached` as preconditions.  
- When no aggregation or standalone expansion is needed.  

**Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` for account expansion.  
- `store_expanded` must be pre-existing for the deliverable.  

**Workflow**  
1. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
2. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
3. Build the account index (`index_accounts`).  
4. Map lines to assign reporting lines (`map_lines`).  
5. Publish once `mapped_rows` is available.  

**Verification**  
- Confirm `period_expanded` and `account_expanded` are present in `available_outputs`.  
- Ensure publication succeeds after `mapped_rows` is generated.  

**Constraints / Guardrails**  
- Irreversible: Applying an operation already performed voids the candidate.  
- Group expansion requires the target group to be the outermost remaining group.  
- Cannot be used for aggregated outputs (`store_totals`) or standalone expansions.  

**Output**  
- The `mapped_rows` output satisfies the deliverable when all prerequisites are met.
