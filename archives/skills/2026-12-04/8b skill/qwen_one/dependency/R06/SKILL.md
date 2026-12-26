

**Skill: Sequential Processing Based on Required Output and Prerequisites**

**Rules:**
1. **Inspect Initial State**: Begin by using `inspect` to identify available outputs and required tools.
2. **Determine Required Output**: Map the target to the appropriate tool(s) based on the following:
   - **`account_expanded`**: Use `expand_account`.
   - **`period_expanded`**: Use `expand_period`.
   - **`store_expanded`**: Use `expand_store`.
   - **`account_index`**: Use `index_accounts` (ensure `dictionary_attached` is present if required).
   - **`mapped_rows`**: Use `index_accounts` → `map_lines` (requires `account_index` and `dictionary_attached`).
   - **`store_totals`**: Use `index_accounts` → `map_lines` → `aggregate` (requires `account_index`, `mapped_rows`, and `dictionary_attached`).
   - **`dictionary_attached`**: Use `load_dictionary`.
3. **Check Prerequisites**: If a prerequisite (e.g., `dictionary_attached`) is missing, load it first.
4. **Execute Steps in Order**: Perform tools sequentially, ensuring each prerequisite is fulfilled before proceeding.
5. **Publish**: Once the required output is achieved, use `publish`.

**Applicability:**
- **Success Cases**: Trajectories like R01–R10 demonstrate successful execution by following this order, e.g., `expand_account` → `publish` for `account_expanded`, or `index_accounts` → `map_lines` → `aggregate` for `store_totals`.
- **Failure Cases**: Trajectories like R11–R20 fail due to missing prerequisites (e.g., `load_dictionary` before `expand_period`) or incorrect ordering (e.g., `expand_period` before `load_dictionary`).

**Unresolved Cases:**
- **Ambiguity in Dependencies**: Some workflows (e.g., R03) expand multiple groups (`account`, `period`, `store`) even when only one is required. This may depend on downstream dependencies not explicitly documented.
- **Optional Steps**: Expansions like `expand_period` in R03 may be necessary for subsequent steps, but their inclusion is not strictly required for the target output.

**Example Workflow for `mapped_rows`:**
1. `inspect` → confirm `dictionary_attached` is present.
2. `index_accounts` → build `account_index`.
3. `map_lines` → assign reporting lines.
4. `publish` → submit `mapped_rows`.

This skill ensures minimal calls by prioritizing required outputs and prerequisite checks, avoiding redundant steps.