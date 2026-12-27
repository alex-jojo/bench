# Source Posting Organization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Organize original postings by expanding store and account groups, loading the account dictionary, mapping lines, and publishing structured financial data to meet the deliverable criteria.

## Possible Strategies
1. **Expand Store Group**: Use `expand_store` to materialize store_expanded if not already present.
2. **Expand Account Group**: Use `expand_account` to materialize account_expanded if not already present.
3. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary if not pre-loaded.
4. **Map Lines**: Use `map_lines` to assign reporting lines to original postings, ensuring alignment with the account dictionary and expanded groups.
5. **Publish**: Submit the worksheet for publication once all required outputs (store_expanded, account_expanded, dictionary_attached, mapped_rows) are materialized.

## Retrieved Lessons
- **Hierarchical Grouping**: Expand store and account groups in sequence to ensure dependency chains (period_expanded is pre-expanded, so no need for `expand_period`).
- **Dictionary Attachment**: `load_dictionary` is critical for mapping lines, as it provides the necessary account codes.
- **Minimal Calls**: Focus on required expansions and mappings to minimize calls (e.g., avoid `aggregate` or `index_accounts` if not needed).

## Execution Checklist
- **Check Store Expansion**: If `store_expanded` is missing, apply `expand_store`.
- **Check Account Expansion**: If `account_expanded` is missing, apply `expand_account`.
- **Check Dictionary Attachment**: If `dictionary_attached` is missing, apply `load_dictionary`.
- **Map Lines**: Apply `map_lines` to generate `mapped_rows`, ensuring alignment with expanded groups and the dictionary.
- **Publish**: Use `publish` only after confirming `source_rows` (from base_worksheet) is properly structured with period, store, account, and signed amount.

## Cautions
- **Resource Constraints**: Verify remaining work units and release candidates before publishing to avoid irreversible errors.
- **Prerequisite Checks**: Ensure `store_expanded` and `account_expanded` are available before mapping or publishing.
- **No Redundancy**: Avoid reapplying operations already performed by the supplier or during this order, as it voids the candidate.
- **Environment Feedback**: Prioritize actions based on current observations; for example, if `dictionary_attached` is already present, skip `load_dictionary`.

Current observations and environment feedback always override this skill.