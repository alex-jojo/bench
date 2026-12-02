---
name: dependency-r07-r02
description: |
  Provisional Skill: **Account Expansion via Shared Prerequisites**
---

### Provisional Skill: **Account Expansion via Shared Prerequisites**

**Purpose**  
Produces the `account_expanded` output by reusing foundational group expansion and indexing operations from a shared prerequisite skill.

**When to Use**  
When workflows require `account_expanded` as a deliverable, leveraging shared group expansion and indexing operations as prerequisites.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: foundational expansions needed | provides: period_expanded, account_expanded, store_expanded, account_index]  
2. Confirm `account_expanded` is available in `available_outputs`  
3. Proceed to downstream operations requiring `account_expanded`  

**Verification**  
Validate `account_expanded` exists in `available_outputs` after invoking the shared prerequisite skill.

**Constraints / Guardrails**  
- Must be executed before mapping (`map_lines`) or dictionary operations  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 1 call for reuse + 3 calls for prerequisite operations)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `account_expanded` output as a prerequisite for downstream operations, leveraging shared group expansion and indexing capabilities.
