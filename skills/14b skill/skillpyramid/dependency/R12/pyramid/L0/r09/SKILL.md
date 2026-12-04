---
name: dependency-r12-r09
description: |
  Provisional Skill: **Period Expansion Enables Account Indexing**
---

### Provisional Skill: **Period Expansion Enables Account Indexing**

**Observations:**  
In trajectory *R09*, the required output `account_index` was generated after expanding the period (`expand_period`) to expose `source_rows`, which were then used by `index_accounts`. The sequence `expand_period → index_accounts → publish` succeeded with a correct submission.  

**Supported Rule:**  
Expanding the period is a prerequisite for indexing accounts when `source_rows` are not already available in the worksheet. This step unlocks the data structure needed for `index_accounts` to link source accounts to supplier keys.  

**Applicability:**  
This applies to tasks requiring `account_index` when `source_rows` are initially absent but become accessible via `expand_period`.  

**Unresolved Cases:**  
- No evidence rules out alternative paths (e.g., expanding stores or accounts first).  
- Unclear if `source_rows` could be obtained via other expansions or pre-existing outputs in different scenarios.  

**Trajectory Evidence:**  
- Step 2: `expand_period` made `source_rows` available.  
- Step 3: `index_accounts` used `source_rows` to produce `account_index`.  
- Step 4: `publish` succeeded with the required output.  

**Note:** A single trajectory cannot confirm this as an *always* rule. Alternative dependencies (e.g., `expand_store` or `expand_account` first) remain plausible in other contexts.
