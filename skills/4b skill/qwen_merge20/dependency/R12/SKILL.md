

```markdown
# Skill: Work Order Execution for Deliverable Requirements

## Application Procedure

1. **Inspect Available Outputs**: Begin by using the `inspect` tool to verify the current worksheet's available outputs and previously applied operations.
2. **Identify Required Output**: Determine the deliverable's required output (e.g., `account_expanded`, `store_expanded`, `period_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `account_index`).
3. **Apply Necessary Tools Sequentially**:
   - **For Group Expansion**: Use `expand_account`, `expand_store`, or `expand_period` to generate the required expanded group (e.g., `account_expanded`, `store_expanded`, `period_expanded`).
   - **For Dictionary Attachment**: Use `load_dictionary` to attach the account dictionary if `dictionary_attached` is required.
   - **For Mapping Lines**: Use `map_lines` after ensuring `dictionary_attached` and relevant group expansions (e.g., `store_expanded`, `period_expanded`).
   - **For Aggregation**: Use `aggregate` only if `mapped_rows` is present.
   - **For Indexing**: Use `index_accounts` after `dictionary_attached` and `period_expanded`.
4. **Publish**: Once the required output is present, use `publish` to submit the worksheet. Publication is valid only if the worksheet meets the deliverable criteria.

## Conditional Rules

- **Group Expansion**: 
  - Use `expand_account` to generate `account_expanded` if required.
  - Use `expand_store` to generate `store_expanded` if required.
  - Use `expand_period` to generate `period_expanded` if required.
  - **Note**: Reapplying an expansion (e.g., `expand_account` after it was already applied) voids the candidate.

- **Dictionary Attachment**:
  - Use `load_dictionary` to produce `dictionary_attached` if it is not already present.
  - **Note**: Failing to attach the dictionary (e.g., in R12) results in a candidate void, invalidating subsequent steps.

- **Mapping Lines**:
  - Use `map_lines` only after `dictionary_attached` is present and relevant group expansions (e.g., `store_expanded`, `period_expanded`) are applied.
  - **Note**: Missing `dictionary_attached` or group expansions leads to a candidate void (e.g., R15, R16).

- **Aggregation**:
  - Use `aggregate` only if `mapped_rows` is present. Otherwise, it voids the candidate (e.g., R17).

- **Indexing**:
  - Use `index_accounts` only after `dictionary_attached` and `period_expanded` are present. Otherwise, it voids the candidate (e.g., R14).

- **Publication**:
  - **Valid**: Only if the required output (e.g., `account_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `account_index`) is present.
  - **Invalid**: If the required output is missing (e.g., R11, R19, R20).

## Unresolved Cases

- **Conflicting Tool Orders**: 
  - In R03 and R05, expanding `account`, `store`, and `period` groups in sequence is valid, but alternative orders (e.g., `expand_account` first, then `expand_period`) are untested and may or may not work.
  - In R10, using `store_expanded` and `period_expanded` is valid, but using `account_expanded` instead is untested.

- **Dictionary Attachment Failures**:
  - In R12, `load_dictionary` failed due to an unconfirmed cause (e.g., missing dictionary in starting stock or tool error). The starting stock includes only `base_worksheet` and `account_expanded`, not the dictionary, which is required for `load_dictionary`.

- **Output Replacement**:
  - In R20, `map_lines` replaced `source_rows` with `mapped_rows`, and `aggregate` replaced `mapped_rows` with `store_totals`. This overwrites required outputs, invalidating the deliverable unless `map_lines` or `aggregate` is skipped.

- **Tool Prerequisites**:
  - In R14, `index_accounts` failed because `dictionary_attached` was missing. However, the interplay between `account_index` (starting stock) and `dictionary_attached` remains unresolved.

- **Group Expansion Dependencies**:
  - In R09, `index_accounts` required `period_expanded`, but `store_expanded` was not tested as a prerequisite. Similarly, in R10, `store_expanded` was used, but `account_expanded` was untested.

- **Publication Constraints**:
  - In R11, `expand_store` failed, but the exact reason (e.g., unexposed group, missing work units) is unresolved. Similarly, in R13, `expand_period` failed, but the cause (e.g., unexposed period) is unverified.

This skill synthesizes the observed patterns and unresolved ambiguities from the 20 sources, ensuring minimal calls and correct output for the deliverable.
```