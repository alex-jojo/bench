---
name: dependency-r02-r17
description: |
  Map lines to reporting rows and aggregate results after foundational setup
---

### Provisional Skill: Mapping Lines Before Aggregation  
**Purpose**  
Map lines to reporting rows and aggregate results after foundational setup steps are completed.  

**When to Use**  
When the worksheet requires `mapped_rows` and `store_totals` as deliverables, triggered after [reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached and account_index | provides: foundational setup].  

**Inputs / Expected Context**  
- `starting_stock` contains supplier batch.  
- `available_outputs` includes `dictionary_attached` and `account_index` from prior execution of `load-dictionary-and-index-accounts`.  

**Workflow**  
1. **Map Lines**: Apply `map_lines` to assign reporting lines to original postings.  
2. **Aggregate**: Use `aggregate` to produce `store_totals` from mapped rows.  

**Verification**  
Confirm `mapped_rows` and `store_totals` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `load-dictionary-and-index-accounts` to have completed successfully.  
- Fails if `map_lines` or `aggregate` are already applied (redundant operations void the candidate).  

**Output**  
Provides `mapped_rows` and `store_totals` for downstream deliverables.
