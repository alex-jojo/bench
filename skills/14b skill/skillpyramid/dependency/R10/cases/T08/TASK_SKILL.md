# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-aggregation task to deliver `store_totals` with period/store/reporting line breakdowns while preserving year-end adjustment entries.

## Possible Strategies
1. Verify prerequisite outputs (dictionary_attached, account_index, mapped_rows)
2. Use existing expansions (account_expanded, period_expanded, store_expanded) from starting stock
3. Map source rows to reporting lines if needed
4. Aggregate by period/store/reporting line
5. Publish when store_totals is available

## Retrieved Lessons
- From dependency-r10-r07: The sequence index → map → aggregate → publish is valid for store totals delivery
- From dependency-r10-r05: Reusing index-accounts-for-account-index avoids redundant expansion steps
- From dependency-r10-r10: Dictionary attachment is prerequisite for account indexing

## Execution Checklist
1. [Check] Confirm `dictionary_attached` exists in available_outputs. If missing:
   - Apply `load_dictionary` to attach account dictionary (costs 0 work units)
2. [Check] Confirm `account_index` exists. If missing:
   - Reuse skill: index-accounts-for-account-index (requires dictionary_attached)
3. [Check] Confirm `mapped_rows` exists. If missing:
   - Apply `map_lines` to assign reporting lines to source postings (costs 1 work unit)
4. Apply `aggregate` with grouping keys: period, store, reporting line (costs 1 work unit)
5. [Check] Confirm `store_totals` appears in available_outputs
6. Execute `publish` to submit deliverable (costs 0 work units)

## Cautions
- Ensure work_units ≥ 2 (required for map_lines + aggregate steps)
- Verify year-end adjustment entries remain unaltered during aggregation
- Do not re-expand groups (account/period/store) unless explicitly required
- Confirm dictionary_attachment is complete before account indexing
- Publication fails if store_totals is incomplete or prerequisites missing

Current observations and environment feedback always override this skill.