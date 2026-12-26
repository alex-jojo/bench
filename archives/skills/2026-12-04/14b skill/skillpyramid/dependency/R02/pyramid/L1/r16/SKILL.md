---
name: dependency-r02-r16
description: |
  Account Index Prerequisite for Mapping Lines (Delegates to Shared Workflow)
---

### Account Index Prerequisite for Mapping Lines

**Observations:**
- In trajectory **R16**, the `expand_account` and `load_dictionary` steps completed successfully, adding `account_expanded`, `source_rows`, and `dictionary_attached` to available outputs. 
- However, invoking `map_lines` resulted in an irreversible failure (`candidate_void`), indicating a missing prerequisite. 
- The `index_accounts` tool (which produces `account_index`) was never executed in this trajectory, suggesting its output is required for `map_lines` to succeed.

**Supported Rule:**
- **`map_lines` requires `account_index` as a prerequisite.** The failure at step 4 implies that without the account index (produced by `index_accounts`), mapping lines cannot proceed.

**Applicability:**
- This rule applies when `map_lines` is invoked without prior execution of `index_accounts`. The trajectory confirms that `account_index` is required but unproduced.

**Unresolved Cases:**
- Whether `dictionary_attached` or other outputs (e.g., `period_expanded`) are also prerequisites for `map_lines` remains untested in this case. The evidence only rules out the absence of `account_index`.

**Alternative Explanations:**
- The failure could theoretically stem from another missing dependency (e.g., incomplete expansions), but the trajectory explicitly shows `source_rows` were available. The most direct missing dependency is `account_index`. 

**Trajectory Reference:**
- **R16**: `map_lines` failed after `expand_account` and `load_dictionary` succeeded, confirming `account_index` is required but unproduced.

## Workflow
[reuse skill: index-accounts-map-lines | when: deliverable requires mapped_rows | provides: account index and line mapping]
