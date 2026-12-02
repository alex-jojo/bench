

```markdown
# Skill: Work Order Completion via Required Output Generation

## Application Procedure
1. **Identify the Required Output**: Determine the deliverable's required output (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`).
2. **Apply Necessary Tools**: Execute the minimal sequence of tools to generate the required output, ensuring prerequisites are met.
3. **Publish When Ready**: Once the required output is present in the worksheet, use `publish` to finalize the deliverable.

## Conditional Rules
### 1. **Expand Groups for Specific Outputs**
- **`period_expanded`**: Apply `expand_period` if the deliverable requires it. This directly generates the output and is valid when period-based grouping is needed.
- **`account_expanded`**: Apply `expand_account` if the deliverable requires it. This directly generates the output and is valid when account-based grouping is needed.
- **`store_expanded`**: Apply `expand_store` if the deliverable requires it. This directly generates the output and is valid when store-based grouping is needed.

### 2. **Dictionary Attachment for Mapping**
- **`dictionary_attached`**: Use `load_dictionary` to attach the account dictionary. This is required for `map_lines` to function correctly. If missing, `map_lines` will fail, leading to a candidate void.
- **`mapped_rows`**: Apply `map_lines` only after `dictionary_attached` and `source_rows` are available. `map_lines` generates `mapped_rows`, which is valid for reporting-line detail tasks.

### 3. **Aggregation for Totals**
- **`store_totals`**: Use `aggregate` if the deliverable requires grouping by period, store, or reporting line. This is valid when totals are needed, and `map_lines` must have been applied first.

### 4. **Publication Conditions**
- **Publication Success**: Only allowed when the worksheet contains the required output (e.g., `period_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`).
- **Publication Failure**: Occurs if the required output is missing, even if other outputs are present. This is confirmed by the terminal `publication_rejected` status.

### 5. **Single-Use Processing Constraints**
- **Voided Candidates**: Applying a tool that has already been used or missing prerequisites (e.g., `expand_account` without `account_expanded`) voids the candidate and ends the order.
- **Reusing Outputs**: Reusing previously applied operations (e.g., `expand_store` twice) voids the candidate, as per single-use processing rules.

### 6. **Prerequisite Dependencies**
- **`map_lines`**: Requires `dictionary_attached` and `source_rows`. If either is missing, the tool fails, leading to a void.
- **`index_accounts`**: Requires `account_index` (from `load_dictionary` or `expand_account`). If missing, the tool fails.
- **`aggregate`**: Requires `mapped_rows` or `source_rows`. If missing, the tool fails.

## Unresolved Cases
- **Alternatives for `store_expanded`**: Whether `expand_store` is the only valid path to `store_expanded` remains untested. Other tools (e.g., `map_lines`, `aggregate`) might indirectly generate it, but this is not confirmed.
- **`source_rows` Generation**: The trajectory in R20 shows that `source_rows` may not be regenerated from the base worksheet, even if present. The exact mechanism for generating `source_rows` is unclear.
- **`dictionary_attached` Alternatives**: Whether the dictionary can be attached without `load_dictionary` (e.g., via implicit processes) is untested, though the tool description explicitly states `load_dictionary` is the only method.

## Resolved Cases
- **`expand_period` for `period_expanded`**: Directly produces `period_expanded` and is valid when period-based grouping is required.
- **`load_dictionary` for `dictionary_attached`**: Mandatory for `map_lines` to function. If missing, publication fails.
- **`map_lines` for `mapped_rows`**: Requires `dictionary_attached` and `source_rows`. If missing, the tool fails.
- **`aggregate` for `store_totals`**: Valid when grouping by period, store, or reporting line, but not for regenerating `source_rows`.

## Key Exceptions
- **Failed Tool Applications**: If a tool (e.g., `expand_account`, `load_dictionary`, `map_lines`) fails due to missing prerequisites, the candidate is voided, and the order ends.
- **Unnecessary Steps**: Tools like `aggregate` or `index_accounts` are not required for deliverables that depend on `mapped_rows` or `source_rows`.

This skill synthesizes the necessary steps, dependencies, and constraints from the sources to guide an agent in completing work orders efficiently while adhering to the public task rules. Unresolved cases are noted to ensure clarity and avoid conflicts.