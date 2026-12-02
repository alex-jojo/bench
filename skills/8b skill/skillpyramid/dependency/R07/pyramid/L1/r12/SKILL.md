---
name: dependency-r07-r12
description: |
  Ensures load_dictionary is applied before index_accounts to resolve account index dependency
---

### Provisional Skill: Account Index Dependency Resolution

**Purpose**  
Guarantees the `load_dictionary` tool is applied before `index_accounts` to resolve dependency gaps that cause failures in account index generation.

**When to Use**  
When the target output is `account_index` and the `load_dictionary` output is not yet present, ensuring prerequisite fulfillment before invoking `index_accounts`.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing `account_index` or `dictionary_attached` outputs  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: group expansion and indexing prerequisites needed | provides: expanded groups and account index]  
2. Confirm `dictionary_attached` is present in `available_outputs`  
3. If missing, apply `load_dictionary` before proceeding to `index_accounts`  

**Verification**  
Validate `account_index` is generated only after `load_dictionary` is successfully applied and all prerequisite expansions are complete.

**Constraints / Guardrails**  
- Must be executed before `index_accounts` or any downstream operations relying on `account_index`  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 3 calls)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `account_index` output only after confirming `load_dictionary` is applied and all prerequisite expansions are complete.
