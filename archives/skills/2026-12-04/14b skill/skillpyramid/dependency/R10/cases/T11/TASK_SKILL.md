# Data Mapping and Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data Mapping and Publication for deliverables requiring one original posting per row with period, store, source account, and signed amount fields.

## Possible Strategies
Sequence index-accounts → expand-account → map-lines → publish when prerequisites are met, reusing existing outputs where possible. Prioritize resource efficiency by avoiding redundant expansions.

## Retrieved Lessons
- **dependency-r10-r05**: Valid workflow for `mapped_rows` delivery: reuse account index creation, expand account groups, map lines, and publish.
- **index-accounts-for-account-index**: Account index generation requires `source_rows` and `dictionary_attached` to be available.
- **dependency-r10-r20**: One original posting per row delivery pattern requires account/period expansion and source row generation.

## Execution Checklist
1. Confirm `store_expanded` is available in starting_stock (already provided).
2. If `account_expanded` is missing, apply `expand_account` to unlock account-specific data.
3. If `account_index` is missing, reuse `index-accounts-for-account-index` (requires `source_rows` and `dictionary_attached`).
4. Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
5. Verify `mapped_rows` contains required fields (period, store, source account, signed amount).
6. Execute `publish` when deliverable criteria are met.

## Cautions
- Avoid redundant processing of already completed steps (e.g., re-expanding groups).
- Monitor work_units to prevent exhausting resources before completion.
- Ensure `dictionary_attached` is available before reusing account indexing skills.
- If `source_rows` is missing, `expand_account` must be executed first to generate them.

Current observations and environment feedback always override this skill.