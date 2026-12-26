---
name: dependency-r09-r09
description: |
  Generate account index by expanding account group and indexing accounts
---

### Skill: Account Index Generation via Expansion and Indexing

**Purpose**  
Produce an account index by expanding the account group and applying indexing logic.

**When to Use**  
- Required when `account_index` is the target output  
- Valid when `account_expanded` is missing from `available_outputs`  

**Inputs / Expected Context**  
- `base_worksheet` from `starting_stock`  
- `period_expanded` and `store_expanded` from `starting_stock`  
- No `account_expanded` in `available_outputs`  

**Workflow**  
1. [reuse skill: expand-group | when: account group missing | provides: account expansion]  
2. Apply `index_accounts` to produce `account_index`  
3. Use `publish` to submit the deliverable  

**Verification**  
- Confirm `account_expanded` is present after expansion  
- Validate `account_index` is generated before publication  

**Constraints / Guardrails**  
- Requires `period_expanded` and `store_expanded` from starting stock  
- Only applicable when `account_expanded` is initially missing  
- Fails if `expand-group` cannot produce `account_expanded`  

**Output**  
- `account_index` as the final deliverable
