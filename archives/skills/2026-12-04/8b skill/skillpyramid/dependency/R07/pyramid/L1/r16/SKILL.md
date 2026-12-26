---
name: dependency-r07-r16
description: |
  Ensures account_index prerequisite is met before map_lines execution
---

### Provisional Skill: **Prerequisite Dependency for `map_lines`**

**Purpose**  
Guarantees the `account_index` prerequisite is fulfilled before invoking `map_lines`, leveraging group expansion and indexing operations from a shared foundation.

**When to Use**  
When workflows require mapping original postings to reporting lines (`mapped_rows`) and depend on `map_lines` as a step. This skill ensures the foundational operations are completed before proceeding.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- `group-expansion-indexing-prerequisites` skill outputs (`period_expanded`, `account_expanded`, `store_expanded`, `account_index`) available in `available_outputs`  
- No pre-existing `account_index` in `available_outputs`  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: expanding groups and indexing accounts is required | provides: expanded groups and account index needed for mapping]  
2. Verify `account_index` is present in `available_outputs`  
3. Proceed to `map_lines` if prerequisite is satisfied  

**Verification**  
Confirm `account_index` exists in `available_outputs` after the reuse step. If absent, the candidate is void and the task terminates.

**Constraints / Guardrails**  
- Must be executed before `map_lines`  
- Requires successful completion of `group-expansion-indexing-prerequisites`  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 5 calls: 4 from group-expansion-indexing-prerequisites + 1 for inspection)  

**Output**  
Provides the validated `account_index` prerequisite required for `map_lines` execution.
