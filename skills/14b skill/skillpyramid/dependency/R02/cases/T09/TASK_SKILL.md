# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Hierarchical data processing to deliver source_rows with period, store, source account, and signed amount for each original posting.

## Possible Strategies
1. Sequentially expand period, store, and account groups to unlock nested data layers (per dependency-r02-r08)
2. Ensure account expansion prerequisites (dictionary attachment and index creation) are met (per dependency-r02-r13)
3. Validate field completeness after mapping (per dependency-r02-r07)

## Retrieved Lessons
- **dependency-r02-r18**: Account expansion (`expand_account`) is critical for data access and must be performed after dictionary attachment and account indexing.
- **hierarchical-data-materialization-workflow**: Sequential expansion (period → store → account) unlocks source_rows when combined with proper indexing.
- **dependency-r02-r07**: Field validation (period, store, account, signed amount) is required for deliverable completeness.

## Execution Checklist
1. **Verify dictionary attachment**:
   - If `dictionary_attached` is missing, use `load_dictionary` (1 work unit)
2. **Create account index**:
   - Use `index_accounts` (1 work unit) to generate `account_index` (prerequisite for `expand_account`)
3. **Expand nested groups**:
   - Use `expand_period` (1 work unit)
   - Use `expand_store` (1 work unit)
   - Use `expand_account` (1 work unit) [Note: Only 3 work units available, so prioritize critical expansions]
4. **Check for source_rows**:
   - Confirm `source_rows` is in `available_outputs` after expansions
5. **Publish**:
   - Use `publish` when deliverable requirements are met

## Cautions
- **Work unit limitations**: Only 3 work units available. Prioritize essential expansions (period, store, account) and avoid redundant operations.
- **Single-use operations**: Reapplying expansions like `expand_account` after `account_expanded` exists will void the candidate.
- **Prerequisite validation**: Always confirm `dictionary_attached` and `account_index` exist before attempting `expand_account`.
- **Field completeness**: Ensure all required fields (period, store, source account, signed amount) are present in `source_rows` before publication.

Current observations and environment feedback always override this skill.