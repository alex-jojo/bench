---
name: dependency-r07-r11
description: |
  Ensures account expansion prerequisites by reusing foundational group expansion and indexing operations
---

### Dependency-R07-R11: Account Expansion Prerequisites

**Purpose**  
Guarantees the account expansion process can proceed by verifying foundational group expansion and indexing operations are completed, leveraging a shared prerequisite skill.

**When to Use**  
When workflows require confirming account expansion readiness, ensuring period, store, and account groups are expanded and indexed before attempting `expand_account`.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: foundational expansion needed | provides: period_expanded, account_expanded, store_expanded, account_index]  
2. Confirm `account_expanded` is available in `available_outputs` before proceeding to `expand_account`  

**Verification**  
Check that `account_expanded` and `account_index` are present in `available_outputs` after the reused skill completes.  

**Constraints / Guardrails**  
- Depends on successful execution of `group-expansion-indexing-prerequisites`  
- Cannot be applied if `account_expanded` is already present  
- Requires sufficient work units (minimum 1 call for reuse)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides confirmation that account expansion prerequisites are met, ensuring `expand_account` can proceed without exposure-related failures.
