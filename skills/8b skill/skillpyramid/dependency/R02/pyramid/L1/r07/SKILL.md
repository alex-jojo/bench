---
name: dependency-r02-r07
description: |
  Generate store totals via indexed mapping with reusable foundational steps
---

### Store Totals Generation via Indexed Mapping  
**Purpose**  
Produce `store_totals` by mapping source rows to reporting lines and aggregating results, leveraging reusable foundational operations for dictionary loading and indexing.

**When to Use**  
When `store_totals` is required as a deliverable, and `starting_stock` includes unprocessed data and the supplier's batch.  

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Load Dictionary and Index Accounts**:  
   [reuse skill: load-dictionary-and-index-accounts | when: supplier's batch available | provides: dictionary_attached and account_index]  
2. **Map Lines**: Apply `map_lines` to assign reporting lines using `account_index`.  
3. **Aggregate**: Use `aggregate` to compute totals by period, store, and line from `mapped_rows`.  
4. **Publish**: Finalize with `publish` after confirming `store_totals` generation via `aggregate`.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, `mapped_rows`, and `store_totals` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `dictionary_attached` or `account_index` are already present (redundant operations void the candidate).  
- `aggregate` must complete successfully; partial work units may block final publication.  

**Output**  
Provides `store_totals` as the final deliverable, validated through `publication_accepted` and `task_success` in trajectory R07.
