# Year-End Adjustment Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-mapping: Deliver original postings with reporting lines assigned to each source account while preserving year-end adjustment entries.

## Possible Strategies
Unlock source_rows via period expansion, then map lines using preloaded account index and dictionary, ensuring year-end adjustments remain intact.

## Retrieved Lessons
- **group-expansion-for-output-unlocking**: Unlock outputs through account/store/period expansion when required.
- **dependency-r12-r20**: Expand store/period groups to enable source_rows for deliverables requiring original postings.
- **dependency-r12-r05**: Map lines after dictionary load and period expansion to produce mapped_rows.

## Execution Checklist
1. **Verify source_rows availability**: Check if `source_rows` is present in `available_outputs`. If missing, proceed to step 2.
2. **Expand period group**: Apply `expand_period` to unlock `source_rows` (required prerequisite for `map_lines`). This is supported by trajectory R05 and R20.
3. **Map lines**: Apply `map_lines` using `source_rows`, `account_index`, and `dictionary_attached` (already in `starting_stock`) to produce `mapped_rows`.
4. **Publish**: Submit the worksheet using `publish` once `mapped_rows` is available.

## Cautions
- Avoid redundant expansions (e.g., `expand_account` is already in `starting_stock`).
- Monitor work unit usage (3 available): `expand_period` (1), `map_lines` (1), and `publish` (0).
- Ensure year-end adjustment entries remain unmodified during mapping (no aggregation or conflicting operations).
- If `source_rows` is not unlocked by `expand_period`, consider expanding `store` group as a fallback (trajectory R10).

Current observations and environment feedback always override this skill.