# Map Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings while preserving year-end adjustment batch entries, ensuring all source postings are mapped and year-end adjustments remain unaltered.

## Possible Strategies
1. Expand the period group to expose period context for accurate mapping.
2. Use the existing `dictionary_attached` and `account_index` to link accounts to supplier records.
3. Apply `map_lines` to assign reporting lines to all source postings, including year-end adjustments.
4. Verify the output `mapped_rows` preserves batch-specific entries and meets the deliverable criteria.

## Retrieved Lessons
- **dependency-r04-r05**: `map_lines` requires `dictionary_attached` and `period_expanded` to produce `mapped_rows`.
- **dependency-r04-r07**: `aggregate` is unnecessary here; direct mapping via `map_lines` suffices.
- **dependency-r04-r08**: Original postings must be exposed via group expansions (store, account, period) before mapping.

## Execution Checklist
1. **Check prerequisites**: Ensure `dictionary_attached` and `period_expanded` are available. If `period_expanded` is missing, expand the period group.
2. **Expand period**: Use `expand_period` to generate `period_expanded` if not already present.
3. **Apply mapping**: Execute `map_lines` to assign reporting lines to all source postings, preserving year-end adjustments.
4. **Validate output**: Confirm `mapped_rows` includes all source postings and maintains batch-specific entries.
5. **Publish**: Submit the worksheet via `publish` when `mapped_rows` meets the deliverable requirements.

## Cautions
- Avoid reprocessing already mapped rows to prevent invalidating the only candidate.
- Ensure `dictionary_attached` aligns with `account_index` to maintain accurate account-linking.
- Verify year-end adjustment entries are not aggregated or modified during mapping.
- If `period_expanded` is missing, expanding the period group is critical for correct mapping.
- Do not use `aggregate` or other tools unrelated to the required `mapped_rows` output.