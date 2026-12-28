# Reporting-line Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account using the worksheet's tools, leveraging pre-expanded account data from starting_stock to generate the required output `mapped_rows`.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to the workbook using `load_dictionary` to enable mapping.
2. **Expand Period**: Open the period group with `expand_period` to resolve period metadata required for mapping.
3. **Map Lines**: Apply `map_lines` to assign reporting lines to source accounts, producing `mapped_rows`.
4. **Publish**: Submit the worksheet for delivery once `mapped_rows` is generated and validated.

## Retrieved Lessons
- **Workflow-Driven Deliverable Resolution**: Sequential application of `load_dictionary`, `expand_period`, and `map_lines` reliably produces `mapped_rows` (workflow-driven-deliverable-resolution).
- **Period Expansion**: `expand_period` is critical for resolving period metadata, ensuring `map_lines` can function (dependency-r12-r05).
- **Dictionary Loading**: `load_dictionary` is essential for mapping lines to source accounts (dependency-r12-r06).

## Execution Checklist
- **Check for `dictionary_attached`**: If missing, apply `load_dictionary` to attach the account dictionary.
- **Check for `period_expanded`**: If missing, apply `expand_period` to open the period group.
- **Apply `map_lines`**: Assign reporting lines to source accounts, generating `mapped_rows`.
- **Publish**: Submit the worksheet when `mapped_rows` is validated as the deliverable.

## Cautions
- **Prerequisite Validation**: Ensure `dictionary_attached` and `period_expanded` are present before applying `map_lines`; missing prerequisites void the candidate.
- **Avoid Redundant Expansions**: `expand_account` or `expand_store` are not required if `account_expanded` is already in starting_stock.
- **Publication Conditions**: Only publish when `mapped_rows` meets the deliverable criteria and all prerequisites are satisfied.

Current observations and environment feedback always override this skill.