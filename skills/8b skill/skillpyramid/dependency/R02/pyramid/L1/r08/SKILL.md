---
name: dependency-r02-r08
description: |
  Expand period, store, and account groups after loading dictionary and index accounts, providing source_rows for delivery.
---

### Group Expansion Sequence for Source Rows with Prerequisite Loading  
**Purpose**  
Expand `period`, `store`, and `account` groups to generate `source_rows`, relying on the foundational `load-dictionary-and-index-accounts` skill for dictionary attachment and account indexing.  

**When to Use**  
When `starting_stock` requires `dictionary_attached` and `account_index` as prerequisites, and the deliverable needs `source_rows` with period, store, and source account details.  

**Inputs / Expected Context**  
- `starting_stock` must include supplier batch and unprocessed data.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached and account_index required | provides: dictionary_attached, account_index]  
2. **Expand Period**: Apply `expand_period` to open the period group.  
3. **Expand Store**: Apply `expand_store` to open the store group.  
4. **Expand Account**: Apply `expand_account` to open the account group.  
5. **Publish Source Rows**: Submit `source_rows` directly for delivery.  

**Verification**  
Confirm `dictionary_attached`, `account_index`, and `source_rows` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `load_dictionary` or `index_accounts` are already applied (redundant operations void the candidate).  
- Skipping expansions (e.g., omitting `account_expanded`) would fail to produce `source_rows`.  

**Output**  
Provides `source_rows` for publication, bypassing intermediate aggregation or mapping steps.
