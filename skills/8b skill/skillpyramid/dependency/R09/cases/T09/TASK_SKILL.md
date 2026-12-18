# Source Rows Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows by expanding store, period, and account groups, loading the account dictionary, and mapping original postings to their reporting lines.

## Possible Strategies
1. Expand the store group to unlock store-level data.
2. Expand the period group to add temporal context.
3. Expand the account group to link postings to source accounts.
4. Load the account dictionary to map accounts to supplier records.
5. Map lines to assign reporting lines to original postings.
6. Validate source_rows existence in available_outputs.
7. Publish when all prerequisites are met.

## Retrieved Lessons
- **Group Expansion Order**: Store → Period → Account (from dependency-r09-r10)
- **Dictionary Dependency**: Mandatory for accurate mapping (from dependency-r09-r17)
- **Single-Use Constraints**: Reapplying expansions or mapping voids the candidate (from dependency-r09-r05)

## Execution Checklist
1. **Check Initial State**: Confirm `base_worksheet` and `account_index` are available.
2. **Expand Store**: Use `expand_store` to generate `store_expanded`.
3. **Expand Period**: Use `expand_period` to generate `period_expanded`.
4. **Expand Account**: Use `expand_account` to generate `account_expanded`.
5. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary.
6. **Map Lines**: Use `map_lines` to assign reporting lines to original postings.
7. **Validate Output**: Confirm `source_rows` appears in `available_outputs`.
8. **Publish**: Use `publish` to submit the worksheet when all requirements are met.

## Cautions
- **Group Expansion Order**: Must follow store → period → account to avoid data inconsistencies.
- **Dictionary Attachment**: Required before mapping to ensure accurate account linkage.
- **Work Unit Limits**: Monitor remaining work units (3 available) to avoid exceeding resource limits.
- **Publication Validity**: Only publish when `source_rows` is confirmed in `available_outputs`.
- **Single-Use Operations**: Reapplying expansions or mapping after success voids the candidate.

Current observations and environment feedback always override this skill.