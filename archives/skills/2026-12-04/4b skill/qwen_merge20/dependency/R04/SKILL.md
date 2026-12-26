

```markdown
# Skill: Work Order Execution for Deliverable Outputs

## Application Procedure
1. **Inspect** the worksheet to identify required outputs and available tools.
2. **Apply necessary tools** in the correct order to generate the required output:
   - For `store_expanded`: Use `expand_store`.
   - For `account_expanded`: Use `expand_account`.
   - For `period_expanded`: Use `expand_period`.
   - For `dictionary_attached`: Use `load_dictionary`.
   - For `mapped_rows`: Use `map_lines` after `load_dictionary` and `expand_period`/`expand_account`.
   - For `store_totals`: Use `aggregate` after `map_lines` and `load_dictionary`.
3. **Publish** when the worksheet meets the deliverable requirements.

## Conditional Rules
- **If** the required output is `store_expanded`:
  - **Must** call `expand_store`.
  - **Do not** call `aggregate` or `map_lines` unless they are part of a dependent workflow.
- **If** the required output is `account_expanded`:
  - **Must** call `expand_account`.
  - **Do not** call `expand_period` unless it is part of a dependent workflow.
- **If** the required output is `period_expanded`:
  - **Must** call `expand_period`.
  - **Do not** call `expand_store` or `expand_account` unless they are part of a dependent workflow.
- **If** the required output is `dictionary_attached`:
  - **Must** call `load_dictionary`.
  - **Do not** call `index_accounts` unless it is part of a dependent workflow.
- **If** the required output is `mapped_rows`:
  - **Must** call `map_lines` after `load_dictionary` and `expand_period`/`expand_account`.
  - **Do not** call `aggregate` unless it is part of a dependent workflow.
- **If** the required output is `store_totals`:
  - **Must** call `aggregate` after `map_lines` and `load_dictionary`.
  - **Do not** call `expand_store` or `expand_account` unless they are part of a dependent workflow.
- **If** the required output is `source_rows`:
  - **Must** ensure `expand_store`, `expand_account`, and `expand_period` are all applied.
  - **Do not** call `map_lines` or `aggregate` unless they are part of a dependent workflow.

## Precedence and Dependencies
- **`load_dictionary`** must be called before `map_lines` or `aggregate`.
- **`expand_account`** must be called before `map_lines` or `aggregate`.
- **`expand_period`** must be called before `map_lines`.
- **`map_lines`** must be called before `aggregate`.
- **`aggregate`** must be called after `map_lines` and `load_dictionary`.

## Unresolved Cases
- **Alternative paths** for `period_expanded`: Could `expand_store` or `expand_account` alone suffice? (R03 vs. R08)
- **Tool reordering**: Can `expand_period` be applied before `expand_account` without affecting `map_lines`? (R02 vs. R10)
- **Dictionary attachment**: Could `dictionary_attached` be achieved without `load_dictionary`? (R04 vs. R19)
- **Invalid tool use**: Can `index_accounts` be applied when `account_index` is already present? (R14)
- **Candidate voids**: Can `expand_period` be applied when `period_expanded` is already present? (R13)

## Output Requirements
- **Publish** only when the worksheet contains the required output and all prerequisites are met.
- **Do not** apply tools that have already been used by the supplier or during this order, as it voids the candidate.
- **Do not** apply tools with missing prerequisites, as it voids the candidate.

## Notes
- **Failed submissions** are treated as evidence against the observed case only. For example, if `map_lines` fails, it does not invalidate other valid paths (e.g., `aggregate`).
- **Generalize** steps that are specific to one episode. For example, `expand_store` is always required for `store_expanded`, but `expand_period` may be optional in some workflows.
- **Preserve** rare exceptions, such as when `load_dictionary` fails due to missing starting_stock (R12) or when `expand_period` voids the candidate (R13).
```