# Ledger Close Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts while preserving year-end adjustment entries, ensuring the final output meets the required deliverable of `mapped_rows`.

## Possible Strategies
1. **Validate Prerequisites**: Confirm the presence of `account_index` and `dictionary_attached` from the starting stock.
2. **Expand Account Groups**: Use `expand_account` to generate `account_expanded`, as it is required for `map_lines`.
3. **Apply Mapping**: Use `map_lines` to assign reporting lines to source rows, ensuring year-end adjustments remain unmodified.
4. **Publish Output**: Submit the worksheet for delivery once `mapped_rows` is generated.

## Retrieved Lessons
- **dependency-r02-r10**: Mapping requires `account_expanded`, `account_index`, and `period_expanded`. `period_expanded` is already available from the starting stock.
- **group-hierarchy-initialization**: Period and account expansions are prerequisites for downstream mapping tools.

## Execution Checklist
1. **Check Prerequisites**: Ensure `account_index` and `dictionary_attached` are present (confirmed from starting stock).
2. **Expand Account**: Apply `expand_account` to generate `account_expanded` (required for `map_lines`).
3. **Apply Map Lines**: Use `map_lines` to assign reporting lines to source rows. Ensure adjustments are preserved by avoiding modification of year-end entries.
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated.

## Cautions
- **Adjustment Preservation**: Ensure `map_lines` does not alter year-end adjustment entries. If adjustments are in a separate group or flagged, they should be excluded from mapping.
- **Single-Use Processing**: Do not reapply `expand_account` after it has been used, as it is single-use.
- **Resource Constraints**: Monitor work units and release candidates to avoid exceeding limits during expansion and mapping steps.

Current observations and environment feedback always override this skill.