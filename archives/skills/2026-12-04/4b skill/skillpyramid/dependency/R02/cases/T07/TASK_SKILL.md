# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts through group expansion, indexing, and mapping to generate `mapped_rows` for publication.

## Possible Strategies
1. **Expand Account Group**: Use `expand_account` to materialize the account hierarchy.
2. **Index Accounts**: Apply `index_accounts` to link source accounts to supplier records.
3. **Map Lines**: Use `map_lines` to assign reporting lines after indexing.
4. **Publish**: Submit the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **Group Expansion Sequence**: `expand_account` must precede `index_accounts` (dependency-r02-r10).
- **Dictionary Attachment**: `load_dictionary` is required to enable `index_accounts` (dependency-r02-r10).
- **Publication Validation**: `publish` is valid only when `mapped_rows` is explicitly generated (dependency-r02-r20).

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for `index_accounts`).
2. **Expand Account**: Apply `expand_account` to generate `account_expanded` (missing in starting stock).
3. **Index Accounts**: Run `index_accounts` to create `account_index` (prerequisite for `map_lines`).
4. **Map Lines**: Execute `map_lines` to produce `mapped_rows` (required output).
5. **Publish**: Use `publish` once `mapped_rows` is confirmed.

## Cautions
- **Missing Prerequisites**: Skip steps if `dictionary_attached` or `account_expanded` is already present.
- **Work Unit Limits**: Use tools efficiently (4 work units available).
- **Publication Rules**: `publish` fails if `mapped_rows` is incomplete or unverified.
- **Order Sensitivity**: `index_accounts` must follow `expand_account`; reverse order voids the candidate.

Current observations and environment feedback always override this skill.