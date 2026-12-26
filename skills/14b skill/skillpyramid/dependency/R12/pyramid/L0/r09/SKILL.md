---
name: dependency-r12-r09
description: |
  Provisional Skill: Account Index Handoff Workflow
---

### Provisional Skill: Account Index Handoff Workflow

**Supported Rule:**  
To generate the `account_index` output, **expanding the period group** (`expand_period`) is required to unlock `source_rows`, which serves as a prerequisite for the `index_accounts` operation. This sequence was validated in trajectory **R09**, where `expand_period` was called before `index_accounts` to satisfy the missing `source_rows` dependency.

**Applicability:**  
This rule applies when the required deliverable is the `account_index` and the initial worksheet lacks `source_rows`. The trajectory confirms that `expand_period` is a viable method to obtain `source_rows`, enabling subsequent indexing. However, the evidence does not confirm whether other expansions (e.g., `expand_account`, `expand_store`) could also provide `source_rows` in alternative scenarios.

**Unresolved Cases:**  
- **Untested Possibility:** Could `expand_account` or another tool also generate `source_rows`? The evidence does not rule this out but also does not confirm it.  
- **Limitation:** This rule is specific to the observed dependency in trajectory R09. A single example cannot establish an *always* rule, and alternative paths may exist depending on worksheet configuration.  

**Observations from R09:**  
- `source_rows` were absent initially but became available after `expand_period` was executed.  
- `index_accounts` succeeded only after `source_rows` were present.  
- Publication was accepted once `account_index` was generated, confirming the deliverable was met.  

**Preserved Alternatives:**  
Other workflows (e.g., reordering operations, using different expansions) remain untested and should not be excluded without further evidence.
