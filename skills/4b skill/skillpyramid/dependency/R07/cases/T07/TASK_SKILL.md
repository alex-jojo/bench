# Reporting-Line Assignment Through Map-Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using the `map_lines` tool when the base worksheet and expanded account data are available.

## Possible Strategies
1. **Verify Pre-Expanded Data**: Confirm `account_expanded` and `period_expanded` are present in the starting stock.
2. **Attach Dictionary**: Use `load_dictionary` if `dictionary_attached` is missing.
3. **Build Index**: Apply `index_accounts` to generate `account_index` if it is not already present.
4. **Map Lines**: Execute `map_lines` to produce `mapped_rows`.
5. **Publish**: Submit the worksheet for publication once `mapped_rows` is generated.

## Retrieved Lessons
- **tool-driven-output-materialization-and-publication-workflow**: Emphasizes sequential tool application to generate required outputs.
- **dependency-r07-r10**: Highlights the necessity of `index_accounts` and `dictionary_attached` for accurate line mapping.

## Execution Checklist
- **Check for dictionary_attached**: If missing, run `load_dictionary` to attach the account dictionary.
- **Check for account_index**: If missing, run `index_accounts` to build the account index.
- **Run map_lines**: Assign reporting lines to original postings, producing `mapped_rows`.
- **Publish**: Submit the worksheet for publication once `mapped_rows` is validated.

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are available before applying `map_lines`.
- **Avoid Redundancy**: Do not reapply `expand_account` or `expand_period` if their expanded outputs are already in the starting stock.
- **Publication Timing**: Publish only after `mapped_rows` is confirmed as the required output.
- **Work Unit Constraints**: Use work units efficiently to avoid exceeding the allowed limit.

Current observations and environment feedback always override this skill.