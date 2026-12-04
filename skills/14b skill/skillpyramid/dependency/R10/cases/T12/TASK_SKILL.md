# Map Source Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to original postings, leveraging pre-attached `account_index` and `dictionary_attached` from starting stock.

## Possible Strategies
Follow the verified workflow from dependency-r10-r05: 
1. Ensure `source_rows` are available via `expand_account` if missing
2. Use pre-existing `account_index` from starting stock
3. Apply `map_lines` to generate `mapped_rows`
4. Confirm output completeness before publication

## Retrieved Lessons
- From dependency-r10-r05: The sequence Index-Accounts → Expand-Account → Map-Lines is optimal for deliverables requiring `mapped_rows`
- From index-accounts-for-account-index: `dictionary_attached` is required for valid account indexing
- From dependency-r10-r01: Store expansion prerequisites must be validated before mapping operations

## Execution Checklist
1. [Verify] Confirm `source_rows` are available in worksheet (check `available_outputs`)
2. [If missing] Apply `expand_account` tool to generate `account_expanded` (which unlocks `source_rows`)
3. [Confirm] Ensure `account_index` exists in starting_stock (already provided)
4. [Confirm] Verify `dictionary_attached` is present (already provided)
5. [Execute] Apply `map_lines` tool to assign reporting lines to postings
6. [Verify] Confirm `mapped_rows` appears in `available_outputs`
7. [Execute] Call `publish` tool to submit deliverable

## Cautions
- Do not re-expand `store_expanded` as it's already in starting_stock
- Ensure `work_units` ≥ 1 before executing `map_lines`
- If `source_rows` are missing, only one `expand_account` call should be made
- Publication will fail if `mapped_rows` is not fully generated

Current observations and environment feedback always override this skill.