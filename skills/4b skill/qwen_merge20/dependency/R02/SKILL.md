

```markdown
# Skill: Work Order Execution with Group Expansion and Output Validation

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and prerequisites using `inspect`.
2. **Expand Groups as Needed**: Apply `expand_period`, `expand_store`, or `expand_account` based on the required deliverable. 
   - `expand_period` is required for period-related deliverables (e.g., `period_expanded`).
   - `expand_store` is required for store-related deliverables (e.g., `store_expanded`).
   - `expand_account` is required for account-related deliverables (e.g., `account_expanded`).
3. **Index Accounts**: Use `index_accounts` only if `dictionary_attached` is present (from starting stock or `load_dictionary`).
4. **Map Lines**: Apply `map_lines` only after `index_accounts` and `expand_account` (for `mapped_rows`).
5. **Aggregate**: Use `aggregate` to produce `store_totals` only after `mapped_rows` and `account_index`.
6. **Publish**: Submit the worksheet only when the required output (e.g., `store_expanded`, `account_expanded`, `store_totals`, `mapped_rows`) is confirmed via `inspect`.

## Conditional Rules
- **Expand Period/Store/Account**: 
  - Apply `expand_period` if the deliverable requires `period_expanded`.
  - Apply `expand_store` if the deliverable requires `store_expanded`.
  - Apply `expand_account` if the deliverable requires `account_expanded`.
  - **Failure**: If `expand_store` or `expand_account` fails (e.g., missing prerequisites), the candidate is voided, and the order ends.
- **Index Accounts**:
  - Requires `dictionary_attached` (from starting stock or `load_dictionary`).
  - **Failure**: If `index_accounts` fails (e.g., missing `dictionary_attached`), the candidate is voided.
- **Map Lines**:
  - Requires `account_index` (from `index_accounts`) and `account_expanded` (from `expand_account`).
  - **Failure**: If `map_lines` fails, the candidate is voided.
- **Aggregate**:
  - Requires `mapped_rows` (from `map_lines`) and `account_index` (from `index_accounts`).
  - **Failure**: If `aggregate` fails, the candidate is voided.
- **Publish**:
  - Valid only when the required output (e.g., `store_expanded`, `account_expanded`, `store_totals`, `mapped_rows`) is present in `available_outputs`.
  - **Failure**: If the required output is missing, the candidate is voided.

## Unresolved Cases
- **Alternative Sequences**: 
  - Can `expand_account` be applied before `expand_period` or `expand_store` without affecting deliverables? 
  - Can `map_lines` be used without `aggregate` for deliverables requiring `mapped_rows`?
- **Dictionary Attached**:
  - Is `dictionary_attached` strictly required for `index_accounts`, or can it be bypassed in some contexts?
- **Prerequisite Conflicts**:
  - If `expand_store` fails due to missing `dictionary_attached`, is there an alternative way to expand the store group?
  - If `index_accounts` fails due to missing `account_expanded`, can `expand_account` be applied first to resolve the dependency?
- **Output Generation**:
  - Can `source_rows` be generated without explicit `map_lines` or `aggregate` steps?
  - Can `store_totals` be produced without `mapped_rows` or `account_index`?

## Notes
- **Reversibility**: All operations are single-use. Reapplying a tool after it has been used voids the candidate.
- **Work Units**: Use work units sparingly to minimize calls. Inspect and publish cost zero work units.
- **Starting Stock**: The base worksheet includes `supplier's batch`, `base_worksheet`, and `dictionary_attached` as available outputs.
- **Legal Reordering**: Independent legal operations (e.g., `expand_period` and `expand_store`) can be reordered, but dependencies (e.g., `index_accounts` before `map_lines`) must be respected.

This skill synthesizes the observed patterns and dependencies from the 20 instances, ensuring minimal calls and correct output validation while preserving unresolved cases for further exploration.
```