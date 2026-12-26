---
name: dependency-r07-r17
description: |
  Ensures mapping of source rows to reporting lines after establishing foundational group expansions and account indexing
---

### Dependency R07-R17: Mapping After Prerequisites

**Purpose**  
Guarantees that source rows are correctly mapped to reporting lines only after all required group expansions and account indexing operations have been completed.

**When to Use**  
When the target deliverable is `mapped_rows` and the `source_rows` and `dictionary_attached` are already available in the starting stock. Requires prior completion of group expansion and account indexing operations.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `source_rows` and `dictionary_attached`  
- All group expansions (`period_expanded`, `account_expanded`, `store_expanded`) and `account_index` must be available from prior processing  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: group expansions and indexing required | provides: period_expanded, account_expanded, store_expanded, account_index]  
2. Execute `map_lines` to assign reporting lines to source accounts using the available `account_index`  
3. Publish the resulting `mapped_rows` when the worksheet meets the deliverable requirements  

**Verification**  
Confirm `mapped_rows` is present in `available_outputs` and all prerequisite outputs from `group-expansion-indexing-prerequisites` are successfully completed before publishing.

**Constraints / Guardrails**  
- Must be used after all group expansion and indexing operations  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 2 calls)  
- Failure to complete prerequisites voids the candidate  

**Output**  
Provides the `mapped_rows` deliverable after confirming all foundational group expansions and account indexing operations have been successfully executed.
