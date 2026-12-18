---
name: dependency-r02-r19
description: |
  Expand account group using preloaded dictionary and index for deliverable-specific processing
---

### Generate Account Index and Expand Account Group

**Purpose**  
Create the account expansion output (`account_expanded`) by reusing foundational dictionary and index operations from a shared skill.

**When to Use**  
When the worksheet requires `account_expanded` as a prerequisite for operations like `map_lines` or `aggregate`, and the `dictionary_attached` state is already established via a prior `load-dictionary-and-index-accounts` call.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch and unprocessed data.  
- `dictionary_attached` must already exist (provided by a prior `load-dictionary-and-index-accounts` call).  
- `account_expanded` must be present in `available_outputs` for downstream operations.  

**Workflow**  
1. [reuse skill: load-dictionary-and-index-accounts | when: dictionary_attached missing | provides: dictionary_attached, account_index]  
2. **Expand Account Group**: Apply `expand_account` to open the account group and produce `account_expanded`.  
3. **Proceed with Deliverable Logic**: Use `account_expanded` and `account_index` to drive subsequent operations like `map_lines` or `aggregate`.  

**Verification**  
Confirm `account_expanded` is present in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` to be pre-established (via `load-dictionary-and-index-accounts`).  
- Fails if `expand_account` is already applied (redundant operations void the candidate).  

**Output**  
Provides `account_expanded` for deliverable-specific processing, assuming `dictionary_attached` and `account_index` are already available via reuse.
