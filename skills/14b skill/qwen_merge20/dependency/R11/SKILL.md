

# Skill: Task Execution for Worksheet Processing

## Application Procedure

1. **Inspect** the worksheet to identify available outputs, remaining work units, and required deliverables.
2. **Determine the target output** (e.g., `account_expanded`, `mapped_rows`, `store_totals`) based on the work order.
3. **Apply prerequisite operations** in the correct sequence, ensuring all dependencies are met:
   - For `account_expanded`: Call `expand_account` immediately.
   - For `store_expanded`: Call `expand_store` directly.
   - For `period_expanded`: Call `expand_period` after expanding account and store groups.
   - For `account_index`: Call `index_accounts` after attaching the dictionary via `load_dictionary`.
   - For `mapped_rows`: Call `map_lines` only after `source_rows` (via `expand_period`) and `account_index` are available.
   - For `store_totals`: Call `aggregate` after `mapped_rows` is produced.
4. **Publish** when the worksheet meets the deliverable, ensuring all required outputs are present in `available_outputs`.

---

## Conditional Rules

### Required Output Dependency Chains

| Target Output       | Required Sequence                                                                 | Prerequisites                                                                 | Notes                                                                 |
|---------------------|------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| `account_expanded`  | `expand_account`                                                                  | None (unless `account_expanded` is missing from `starting_stock`)           | Avoid redundant expansions unless required by other operations.     |
| `store_expanded`    | `expand_store`                                                                    | None (unless `store_expanded` is missing from `starting_stock`)             | Do not call `expand_account` or `expand_period` unless needed.      |
| `period_expanded`   | `expand_period` after `expand_account` and `expand_store`                         | `account_expanded`, `store_expanded` must be available                      | `source_rows` may be required for downstream operations.            |
| `account_index`     | `load_dictionary` → `index_accounts`                                              | `dictionary_attached` (from `load_dictionary`) must be available            | `account_expanded` is typically present in `starting_stock`.        |
| `mapped_rows`       | `load_dictionary` → `index_accounts` → `expand_period` → `map_lines`              | `dictionary_attached`, `account_index`, `source_rows` (from `expand_period`) | `expand_account` and `expand_store` may be optional if already present. |
| `store_totals`      | `load_dictionary` → `index_accounts` → `expand_period` → `map_lines` → `aggregate` | `dictionary_attached`, `account_index`, `mapped_rows`                       | `expand_account` and `expand_store` may be optional if already present. |

---

## Unresolved Cases

1. **Dictionary Dependency Conflicts**:  
   - Unclear if `load_dictionary` requires `account_index` (as in R14) or if `index_accounts` depends on `dictionary_attached` (as in R12).  
   - No evidence confirms the exact dependency between these tools.

2. **Redundant Expansions**:  
   - Whether `expand_account` or `expand_store` can be skipped if their outputs are already in `starting_stock` (e.g., R02, R03).  
   - Trajectories like R05 and R06 suggest they are optional but not universally confirmed.

3. **Publication Triggers for `source_rows`**:  
   - Trajectory R20 shows `source_rows` may suffice for publication, but R08 and R13 imply further processing (e.g., `map_lines`) might be required.  
   - Uncertainty remains about whether `source_rows` alone meets deliverables like "one original posting per row."

4. **Alternative Sequences**:  
   - Reordering `load_dictionary` and `index_accounts` (R06, R12) or `expand_account` and `expand_period` (R13) may work in untested scenarios.  
   - No evidence rules out non-standard sequences unless explicitly required by the deliverable.

---

## Output Requirements

- **Publish only when** the worksheet contains all required outputs (e.g., `mapped_rows`, `store_totals`, or `account_expanded`).  
- **Avoid voiding candidates** by applying operations with missing prerequisites (e.g., `map_lines` without `source_rows`, `index_accounts` without `dictionary_attached`).  
- **Minimize calls** by reusing outputs from `starting_stock` and avoiding redundant expansions (e.g., `expand_account` if `account_expanded` is already available).  

---

## Example Workflow for `mapped_rows`

1. `inspect` → Confirm `source_rows` and `dictionary_attached` are missing.  
2. `load_dictionary` → Attach the account dictionary.  
3. `index_accounts` → Build the account index.  
4. `expand_period` → Unlock `source_rows`.  
5. `map_lines` → Assign reporting lines to postings.  
6. `publish` → Submit the worksheet with `mapped_rows` as the deliverable.  

**Note**: Steps 2–5 may be reordered if `dictionary_attached` and `account_index` are already present in `starting_stock`.