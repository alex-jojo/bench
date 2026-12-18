# Reporting-Line Mapping with Group Expansion and Dictionary Attachment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map source postings to reporting lines by expanding required groups, loading the dictionary, and applying line mapping to generate `mapped_rows` for delivery.

## Possible Strategies
1. Load the account dictionary to enable accurate line assignment.
2. Expand account and period groups to unlock source rows for mapping.
3. Use `map_lines` with the dictionary and expanded groups to generate `mapped_rows`.
4. Validate the output before publication.

## Retrieved Lessons
- **Dictionary Prerequisite**: `load_dictionary` is required before mapping to ensure accurate line assignment (from `dependency-r04-r05`).
- **Group Expansion**: Account and period groups must be expanded atomically using `expand_account` and `expand_period` (from `dependency-r04-r10`).
- **Single-Step Reuse**: Group expansions and dictionary loading must be performed as standalone steps (from `expand-group`).

## Execution Checklist
- **Check Dictionary Attachment**: Use `inspect` to confirm `dictionary_attached` is in `available_outputs`. If missing, execute `load_dictionary`.
- **Expand Account Group**: Apply `expand_account` to generate `account_expanded` (required for `index_accounts`).
- **Expand Period Group**: Apply `expand_period` to generate `period_expanded` (unlocks `source_rows` for mapping).
- **Map Lines**: Execute `map_lines` with `dictionary_attached` and expanded groups to produce `mapped_rows`.
- **Publish**: Confirm `mapped_rows` is in `available_outputs` and call `publish` to submit the deliverable.

## Cautions
- **Missing Dictionary**: Without `dictionary_attached`, mapping fails irreversibly.
- **Incorrect Group Order**: Expanding groups out of order (e.g., mapping before expansion) voids the workflow.
- **Prerequisite Dependency**: `store_expanded` from `starting_stock` is required but not sufficient; account/period expansions are mandatory.
- **Resource Limits**: Use `inspect` to monitor `remaining_calls` and `work_units` to avoid exceeding limits.

Current observations and environment feedback always override this skill.