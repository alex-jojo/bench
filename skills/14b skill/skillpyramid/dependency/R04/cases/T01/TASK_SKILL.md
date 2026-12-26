# Account Index Creation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by directly applying the `index_accounts` tool if prerequisites are met, or sequence expansion and attachment operations to unlock data when necessary.

## Possible Strategies
- Directly apply `index_accounts` if the worksheet contains the required source data and prerequisites.
- If data is nested, expand groups in sequence (store → account → period) to unlock access.
- Attach the account dictionary if required for indexing operations.

## Retrieved Lessons
- **group-expansion-sequence-for-data-unlocking**: Suggests expanding groups in order (store → account → period) to unlock nested data.
- **dependency-r04-r20**: Emphasizes minimal steps to unlock required outputs, avoiding redundant processing.
- **dependency-r04-r16**: Highlights that dictionary attachment may be a prerequisite for indexing operations.

## Execution Checklist
1. **Verify prerequisites**: Check if `index_accounts` can be applied directly using `inspect` to confirm availability of source data and no missing dependencies.
2. **Expand groups if needed**: If `account_expanded` is missing, expand the account group using `expand_account` to unlock nested data.
3. **Attach dictionary if required**: If `dictionary_attached` is missing, apply `load_dictionary` to ensure reference keys are available.
4. **Execute index_accounts**: Run `index_accounts` to produce the required `account_index` output.
5. **Confirm deliverable**: Use `inspect` to verify `account_index` is in `available_outputs` before publishing.

## Cautions
- Avoid redundant expansions (e.g., store or period) if they are not required to unlock `account_index`.
- Verify that `index_accounts` does not have missing prerequisites (e.g., `source_rows`, `dictionary_attached`) before applying it.
- If `index_accounts` fails due to missing data, consider expanding the account group or attaching the dictionary as a corrective step.

Current observations and environment feedback always override this skill.