---
name: dependency-r07-r13
description: |
  Provisional Skill: Store Expansion Requires Group Expansion Prerequisites
---

### Provisional Skill: Store Expansion Requires Group Expansion Prerequisites

**Purpose**  
Ensures `expand_store` is only executed after foundational group expansion operations are completed via the `group-expansion-indexing-prerequisites` skill.

**When to Use**  
When attempting `expand_store` and the worksheet lacks required group expansion outputs (`period_expanded`, `account_expanded`, `store_expanded`) or account index (`account_index`).

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- `group-expansion-indexing-prerequisites` skill must be completed first  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: expand_store | provides: account_expanded]  
2. Attempt `expand_store` to produce `store_expanded`  
3. If prerequisites missing (e.g., `account_expanded`), void candidate  

**Verification**  
Confirm `store_expanded` is present in `available_outputs` after successful prerequisite completion.  

**Constraints / Guardrails**  
- Must follow `group-expansion-indexing-prerequisites` execution  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 1 call for reuse + 1 for expand_store)  
- Failure to complete prerequisites voids the candidate  

**Output**  
Provides `store_expanded` output only when all foundational group expansions and indexing are successfully completed.
