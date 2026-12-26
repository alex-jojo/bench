---
name: dependency-r10-r04
description: |
  Expand account group using expand-group when dictionary is attached, then generate account_index for direct indexing
---

### Provisional Skill: **Direct Indexing with Pre-Attached Dictionary and Group Expansion**

**Purpose**  
Expand the account group using `expand-group` when the dictionary is pre-attached, then generate `account_index` for direct indexing.

**When to Use**  
- When the deliverable requires `account_index` and the `dictionary_attached` output is already present.  
- When account expansion (`account_expanded`) is needed as a prerequisite for indexing.  

**Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` from starting_stock.  
- The target output is `account_index`, requiring `account_expanded` as an intermediate step.  

**Workflow**  
1. [reuse skill: expand-group | when: dictionary_attached | provides: expand_account]  
2. Call `index_accounts` to generate `account_index` using the expanded account group.  
3. Publish the worksheet once `account_index` is produced.  

**Verification**  
- Confirm `account_expanded` and `account_index` are present in `available_outputs`.  
- Ensure publication succeeds after the expanded group and index are available.  

**Constraints / Guardrails**  
- Irreversible: Applying `expand-group` after `account_expanded` is already present voids the candidate.  
- Requires `dictionary_attached` to be available initially.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

**Output**  
- The `account_index` directly satisfies the deliverable, with `account_expanded` as an intermediate expanded group.
