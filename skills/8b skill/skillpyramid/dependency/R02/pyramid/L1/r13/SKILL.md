---
name: dependency-r02-r13
description: |
  Validate account expansion depends on prior indexing via reusable foundation skill
---

### Provisional Skill: **Account Expansion Requires Prior Indexing**

**Purpose**  
Validate that `expand_account` depends on `account_index` being generated from `index_accounts`, now delegated to a reusable foundation skill.

**When to Use**  
When the target deliverable requires `account_expanded` and the `account_index` is not yet available. This rule ensures proper prerequisite flow for account grouping operations.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- The worksheet must have `dictionary_attached` and `account_index` as prerequisites for `expand_account`.  

**Workflow**  
1. **Reuse Foundation Skill**: [reuse skill: load-dictionary-and-index-accounts | when: dictionary_missing | provides: index_prerequisites]  
2. **Expand Account**: Apply `expand_account` to open the account group, which requires `account_index` from step 1.  

**Verification**  
Confirm `account_expanded` is available in `available_outputs` after successful execution. Check that `dictionary_attached` and `account_index` are present from the reused skill.  

**Constraints / Guardrails**  
- Requires `load-dictionary-and-index-accounts` to be executed first.  
- Fails if `expand_account` is attempted without `account_index` (prerequisite gap).  
- Cannot be used if `dictionary_attached` or `account_index` already exist (redundant operations void the candidate).  

**Output**  
Provides `account_expanded` as the deliverable, dependent on successful execution of the reused foundation skill.
