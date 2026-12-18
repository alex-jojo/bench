---
name: dependency-r08-r09
description: |
  Generate account index via store expansion with reusable group expansion
---

### Dependency-r08-r09: Account Index Generation via Store Expansion

**Purpose**  
Produce an account index by first expanding the store group, then mapping accounts to supplier keys. This skill reuses the generalized group expansion capability to ensure consistency with downstream operations.

**When to Use**  
When the deliverable requires an `account_index` and the worksheet contains `account_expanded` and `period_expanded` from starting_stock. This skill assumes `source_rows` is a hidden prerequisite for `index_accounts`.

**Inputs / Expected Context**  
- `account_expanded` and `period_expanded` from starting_stock  
- No prior expansion of the store group by the supplier or during this order  
- `dictionary_attached` for account mapping (implicit prerequisite)  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: expand store | provides: store expansion]  
2. Apply `index_accounts` to `source_rows` to produce `account_index`  
3. Publish `account_index` as the deliverable  

**Verification**  
Confirm `account_index` appears in `available_outputs` and matches expected structure. If expansion fails, the candidate is voided.  

**Constraints / Guardrails**  
- Single-use: Reapplying group expansion voids the candidate  
- Prerequisites: `source_rows` must be available before `index_accounts`  
- Irreversibility: Failed expansion permanently blocks downstream steps  

**Output**  
The `account_index` mapping linking source accounts to supplier record keys, ready for downstream aggregation or reporting.
