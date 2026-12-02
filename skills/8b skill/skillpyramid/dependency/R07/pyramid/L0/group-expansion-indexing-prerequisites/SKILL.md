---
name: group-expansion-indexing-prerequisites
description: |
  Establishes core operations for expanding period, account, and store groups and creating account indexes
---

### Group Expansion and Indexing Prerequisites

**Purpose**  
Executes the foundational operations of `expand_period`, `expand_account`, `expand_store`, and `index_accounts` to prepare the worksheet for downstream processing like mapping, aggregation, and dictionary attachment.

**When to Use**  
When workflows require expanding grouping keys (`period_expanded`, `account_expanded`, `store_expanded`) or creating an account index (`account_index`) as prerequisites for higher-level operations.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: no pre-existing expansions | provides: period, account, store expansion and account indexing]  
2. Expand period group (`expand_period`) to produce `period_expanded`  
3. Expand account group (`expand_account`) to produce `account_expanded`  
4. Expand store group (`expand_store`) to produce `store_expanded`  
5. Index accounts (`index_accounts`) to produce `account_index`  

**Verification**  
Confirm all four outputs (`period_expanded`, `account_expanded`, `store_expanded`, `account_index`) are present in `available_outputs` before proceeding to higher-level operations.

**Constraints / Guardrails**  
- Must be executed before mapping (`map_lines`), aggregation (`aggregate`), or dictionary operations  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 4 calls)  
- Failure to complete all four steps voids the candidate  

**Output**  
Provides the expanded group outputs and account index required as prerequisites for downstream operations like reporting-line assignment, store totals calculation, and dictionary attachment.
