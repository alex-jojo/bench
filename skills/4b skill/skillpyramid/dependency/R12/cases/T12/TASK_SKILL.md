# Ledger Close Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map source accounts to reporting lines while preserving year-end adjustment entries in financial worksheets, ensuring equal signed amounts are maintained.

## Possible Strategies
1. Verify pre-loaded account index (`account_index`) and dictionary (`dictionary_attached`) are available
2. Apply `map_lines` tool to assign reporting lines to source accounts
3. Validate output preserves year-end adjustments (unaltered entries)
4. Publish when mapped_rows meets deliverable criteria

## Retrieved Lessons
- **workflow-driven-deliverable-resolution**: Sequential application of tools (index_accounts → load_dictionary → map_lines) ensures correct output generation
- **dependency-r12-r06**: Account indexing and dictionary loading are prerequisites for successful mapping
- **dependency-r12-r07**: Mapping requires dictionary attachment and index creation before aggregation

## Execution Checklist
1. [Inspect] Confirm `account_index` and `dictionary_attached` are present in available_outputs
2. [Apply] Execute `map_lines` to generate `mapped_rows` from `source_rows`
3. [Verify] Ensure year-end adjustment entries (marked as "adjustment" in source_rows) remain unaltered
4. [Check] Confirm `mapped_rows` contains equal signed amounts for preserved entries
5. [Publish] Submit worksheet when all criteria are met (no missing prerequisites)

## Cautions
- Do not reapply `map_lines` if already executed (voids candidate)
- Preserve year-end adjustments by avoiding modifications to "adjustment" tagged entries
- Verify `source_rows` contain both regular transactions and year-end adjustments
- Check that `account_index` and `dictionary_attached` are not already processed in this order
- Use `inspect` to confirm all required outputs (mapped_rows, store_totals) are present before publishing

Current observations and environment feedback always override this skill.