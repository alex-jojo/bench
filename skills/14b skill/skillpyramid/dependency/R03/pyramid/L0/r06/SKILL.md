---
name: dependency-r03-r06
description: |
  Provisional Skill: **Load Dictionary, Index Accounts, Map Lines, Publish**
---

### Provisional Skill: **Load Dictionary, Index Accounts, Map Lines, Publish**

#### Supported Rules:
1. **Prerequisite Order**: When the required output is `mapped_rows`, first attach the account dictionary (`load_dictionary`), then build the account index (`index_accounts`), followed by mapping lines (`map_lines`). This sequence ensures dependencies (e.g., `account_index` for `map_lines`) are satisfied before final publication.
2. **Publication Trigger**: Publish immediately after generating `mapped_rows` if the worksheet meets the deliverable, as confirmed by `terminal.task_success` in this case (trajectory R06).

#### Applicability:
- **Observed Conditions**: Starting stock includes `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). No expansions were needed, as they were already present.
- **Resource Constraints**: Sufficient work units (7 initially) to complete the sequence without exhaustion.

#### Unresolved Cases:
- **Alternative Paths**: If `account_expanded` or other groups were missing from starting stock, expansions (`expand_account`, `expand_period`, etc.) might be required first. This case does not test such scenarios.
- **Dictionary Dependency**: Assumes `load_dictionary` is always required for `index_accounts`. If the dictionary were pre-attached, this step could be skipped.

#### Evidence:
- Trajectory R06 successfully completed with 4 calls: `load_dictionary` → `index_accounts` → `map_lines` → `publish`.
- Observations confirm `mapped_rows` were generated and accepted via publication, with no irreversibly failed steps.

#### Untested Possibilities:
- Whether `load_dictionary` can be skipped if the dictionary is already attached (e.g., in starting stock).
- Whether `map_lines` could be reordered with other operations if dependencies change.
