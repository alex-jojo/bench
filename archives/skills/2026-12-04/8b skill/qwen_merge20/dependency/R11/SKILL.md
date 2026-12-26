

```markdown
# Skill: Comprehensive Work Order Processing for Financial Worksheet Tasks

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify `available_outputs` and `starting_stock`. Verify if required deliverables (e.g., `account_expanded`, `store_totals`) are already present or need processing.
2. **Determine Deliverable Type**: Based on the target (e.g., "Hand off worksheet with materialized account codes", "Store handoff"), identify the required output (e.g., `account_expanded`, `store_expanded`, `mapped_rows`, `store_totals`).
3. **Execute Prerequisite Steps**:
   - For `account_expanded`, `period_expanded`, or `store_expanded`: Expand the corresponding group (`expand_account`, `expand_period`, `expand_store`) **only if** the group is the outermost remaining group (per R13). If not, expand prerequisite groups first.
   - For `mapped_rows`: Ensure `account_index` (via `index_accounts`) and `period_expanded` (via `expand_period`) are present. If `dictionary_attached` is missing, load it first (R12).
   - For `store_totals`: Use `aggregate` after generating `mapped_rows` via `map_lines`, which requires `account_index` and `period_expanded`.
4. **Validate Outputs**: After each tool, check if the output is in `available_outputs` via `inspect`. If missing, retry the tool or resolve dependencies (e.g., load dictionary, expand groups).
5. **Publish When Ready**: Once the deliverable matches the target (e.g., `store_expanded` for "Store handoff"), use `publish` to submit the worksheet. Avoid premature publication if prerequisites (e.g., `source_rows`) are missing (R15).

## Conditional Rules
- **Direct Expansion for Materialization**:
  - If the deliverable is `account_expanded`, execute `expand_account` (R01). No other expansions are needed.
  - If the deliverable is `store_expanded`, execute `expand_store` (R02). Ensure `account_expanded` or `period_expanded` is already present (R11).
  - If the deliverable is `period_expanded`, execute `expand_period` (R03). No other expansions are needed.
- **Mapping Workflow**:
  - For `mapped_rows`, sequence: `load_dictionary` → `index_accounts` → `expand_period` → `map_lines` (R05, R06). If `dictionary_attached` is already present, skip `load_dictionary` (R14).
- **Aggregation Workflow**:
  - For `store_totals`, sequence: `index_accounts` → `expand_period` → `map_lines` → `aggregate` (R07). Ensure `dictionary_attached` is present (R12).
- **Dependency Checks**:
  - `index_accounts` requires `dictionary_attached` (R12). If absent, use `load_dictionary` first.
  - `map_lines` requires `source_rows` (R15). If absent, ensure `expand_period` or `expand_account` is used to generate it (R08).
  - `aggregate` requires `mapped_rows` (R17). If absent, execute `map_lines` first.
- **Avoid Redundant Tools**:
  - Do not call `load_dictionary` if `dictionary_attached` is already in `starting_stock` (R14).
  - Do not call `expand_store` if `account_expanded` or `period_expanded` is missing (R11).

## Unresolved Cases
1. **Expansion Order Conflicts**: 
   - If `expand_store` fails due to missing prerequisites (e.g., `account_expanded`), the exact dependency chain is unclear (R11). Test whether `expand_account` or `expand_period` must precede it.
2. **Alternative Paths for `mapped_rows`**:
   - Could `store_expanded` be a prerequisite for `map_lines` in some workflows (R10)? The evidence does not confirm or deny this.
3. **`source_rows` Availability**:
   - If `source_rows` is available via `expand_period` but publication fails (R20), the cause could be incomplete formatting or untested dependencies (e.g., missing `map_lines`).
4. **Tool Prerequisite Ambiguity**:
   - Does `index_accounts` depend on `load_dictionary` (R12) or can it succeed without it? The evidence rules out the latter but does not confirm all possible scenarios.
5. **Generalization of Rules**:
   - Rules like "expand outermost groups first" (R13) apply to specific cases but may not generalize to all workflows. Test for variations in group hierarchies.

## Notes
- **Failure Handling**: A failed step (e.g., `expand_store` voiding the candidate) indicates missing prerequisites, not necessarily incorrect order (R11).
- **Optimal Call Count**: Prioritize sequences with minimal calls (e.g., R02: 4 calls for `expand_store` → `publish`).
- **Publication Validity**: Only publish if the worksheet matches the deliverable exactly (e.g., `store_expanded` for "Store handoff", `mapped_rows` for "Reporting-line assignment").
```