

```markdown
# Skill: Comprehensive Workflow for Deliverable Generation

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `available_outputs`, `starting_stock`, and remaining work units.
2. **Identify Target Deliverable**: Determine the required output from the task (e.g., `period_expanded`, `mapped_rows`, `store_totals`, etc.).
3. **Execute Conditional Steps**: Follow the appropriate sequence based on the deliverable, ensuring prerequisites are met.
4. **Publish**: Once the deliverable is complete, use `publish` to finalize the worksheet.

## Conditional Rules

### 1. **Direct Expansion for Single-Group Outputs**
- **If** the target is `period_expanded`, `store_expanded`, or `account_expanded`:
  - Apply `expand_period`, `expand_store`, or `expand_account` directly.
  - Publish immediately after expansion.
  - **Exception**: If other outputs (e.g., `mapped_rows`, `store_totals`) are required, this sequence fails.  
  - **Prerequisite**: Ensure the base worksheet contains the supplier's batch (`base_worksheet`).

### 2. **Dictionary-Driven Workflows**
- **If** the target is `dictionary_attached`:
  - Apply `load_dictionary` directly.
  - Publish after attaching the dictionary.
  - **Exception**: If `mapped_rows` or `store_totals` are required, this sequence fails.
  - **Prerequisite**: Confirm `base_worksheet` and `account_index` are available.

### 3. **Mapping Lines for `mapped_rows`**
- **If** the target is `mapped_rows`:
  - **Sequence**: `load_dictionary → expand_account → map_lines → publish`.
  - **Prerequisites**:
    - `dictionary_attached` must be present.
    - `account_expanded` must be available.
    - `source_rows` must exist in `available_outputs`.
  - **Exception**: If `store_expanded` or `period_expanded` are required, this sequence may need adjustment.

### 4. **Aggregation for `store_totals`**
- **If** the target is `store_totals`:
  - **Sequence**: `load_dictionary → map_lines → aggregate → publish`.
  - **Prerequisites**:
    - `dictionary_attached` must be attached.
    - `mapped_rows` must be generated.
  - **Exception**: If `mapped_rows` is not required, skip `map_lines`.

### 5. **Source Rows Generation**
- **If** the target is `source_rows`:
  - **Sequence**: `expand_period → expand_store → expand_account → publish`.
  - **Prerequisites**:
    - `base_worksheet`, `period_expanded`, `store_expanded`, and `account_expanded` must be available.
    - `account_index` and `dictionary_attached` must be present (if mapping is involved).
  - **Exception**: If `map_lines` or `aggregate` are required, this sequence may need modification.

### 6. **Avoid Redundant Operations**
- **If** `account_index` is already in `available_outputs`:
  - Skip `index_accounts` to avoid voiding the candidate.
- **If** `dictionary_attached` is missing:
  - Apply `load_dictionary` before any mapping or indexing steps.

### 7. **Prerequisite Checks**
- **Before `map_lines`**:
  - Ensure `source_rows` and `dictionary_attached` are available.
- **Before `aggregate`**:
  - Ensure `mapped_rows` is generated.
- **Before `publish`**:
  - Confirm the deliverable is fully met and no prerequisites are missing.

## Unresolved Cases
- **Ambiguous Dependencies**: The order of `expand_*` operations (e.g., `period → store → account`) may vary depending on worksheet structure, but this skill assumes a standard sequence.
- **Missing Prerequisites**: If `source_rows` are not available, `map_lines` will fail. However, the base worksheet may implicitly contain `source_rows` in untested scenarios.
- **Tool Order Flexibility**: Some steps (e.g., `load_dictionary` vs. `expand_account`) may be reordered without invalidating the workflow, but this skill assumes a validated sequence.
- **Unobserved Constraints**: Work unit limits or unmentioned dependencies (e.g., group nesting) could affect outcomes but are not addressed here.

## Notes
- This skill prioritizes minimal calls and direct paths for single-output deliverables.
- Conflicts between rules (e.g., `expand_store` vs. `map_lines`) are resolved by checking prerequisites and available outputs.
- All steps are based on evidence from the provided trajectories, with exceptions noted where uncertainty persists.
```