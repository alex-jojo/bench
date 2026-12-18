---
name: sequential-account-expansion
description: |
  Expand period, store, and account groups sequentially after loading dictionary and indexing accounts.
---

### Sequential Account Expansion

**Purpose**  
Expand `period`, `store`, and `account` groups in sequence to achieve `account_expanded`, relying on a preloaded dictionary and account index.

**When to Use**  
When the worksheet requires `account_expanded` as the final output, with no downstream mapping or aggregation. Requires the initial worksheet to contain unprocessed groups and the supplier's batch.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Load Dictionary & Index Accounts**:  
   [reuse skill: load-dictionary-and-index-accounts | when: dictionary and index needed | provides: dictionary and index]  
2. **Expand Groups**:  
   - Apply `expand_period` to open the outermost period group.  
   - Apply `expand_store` to open the next store group.  
   - Apply `expand_account` to unlock account_expanded.  
3. **Publish**: Once `account_expanded` is generated, publish the worksheet directly.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, and `account_expanded` are present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Expansion order must follow period → store → account to comply with the "outermost remaining group" constraint.  

**Output**  
Provides `account_expanded`, enabling direct publication without downstream steps like `map_lines` or `aggregate`.
