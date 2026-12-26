# Index-Expand-Map-Publish Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to deliver `mapped_rows` by generating account index, expanding account groups, mapping source rows, and publishing.

## Possible Strategies
Follow the proven sequence: Load dictionary → Expand account → Index accounts → Map lines → Publish. This leverages retrieved skills for optimal resource use.

## Retrieved Lessons
- **dependency-r10-r05**: Confirmed workflow: reuse index-accounts-for-account-index after expanding account to generate `account_index`, then map lines and publish.
- **index-accounts-for-account-index**: Requires `source_rows` (from `expand_account`) and `dictionary_attached` (from `load_dictionary`) to generate `account_index`.

## Execution Checklist
1. **Check for dictionary**: If `dictionary_attached` is missing, apply `load_dictionary` first.
2. Apply `expand_account` to unlock `source_rows` (prerequisite for indexing).
3. Reuse `[reuse skill: index-accounts-for-account-index | when: source_rows + dictionary_attached available | provides: account_index]` to generate `account_index`.
4. Apply `map_lines` to assign reporting lines to `source_rows`, producing `mapped_rows`.
5. Execute `publish` when `mapped_rows` is available and all prerequisites are met.

## Cautions
- Ensure `dictionary_attached` is loaded before indexing to avoid voiding the candidate.
- Avoid redundant calls: `expand_store` or `aggregate` are irrelevant here.
- Verify `mapped_rows` exists before publishing to prevent incomplete submissions.

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: index-accounts-for-account-index | when: the workflow needs index-accounts-for-account-index | provides: Generate account index linking source accounts to supplier record keys.]