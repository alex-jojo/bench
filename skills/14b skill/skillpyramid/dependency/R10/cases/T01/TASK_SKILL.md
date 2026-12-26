# Account Index Handoff Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by validating prerequisites and executing necessary operations in a resource-efficient sequence for worksheet-index-generation tasks.

## Possible Strategies
Validate worksheet state first, then generate account index directly if prerequisites are met, avoiding unnecessary expansions or mappings. This follows patterns from dependency-r10-r19 (expand-account-first) and dependency-r10-r06 (prerequisite validation).

## Retrieved Lessons
- **inspect-and-validate-prerequisites**: Ensures no prior operations have consumed required resources (e.g., source_rows) before executing expand_account or index_accounts.
- **dependency-r10-r19**: Confirms that expand_account must be executed first to expose source_rows, which is a prerequisite for index_accounts.
- **dependency-r10-r06**: Highlights the importance of validating that operations like index_accounts are only executed when their prerequisites (e.g., source_rows, dictionary_attached) are satisfied.

## Execution Checklist
1. **Inspect** the worksheet to confirm available outputs, remaining resources, and starting_stock contents.
2. **Validate prerequisites** for `expand_account` using [reuse skill: inspect-and-validate-prerequisites] to ensure the account group is available.
3. **Execute `expand_account`** if source_rows are missing (as indicated by initial_observation) to expose required data.
4. **Validate prerequisites** for `index_accounts` using [reuse skill: inspect-and-validate-prerequisites] to confirm source_rows are present.
5. **Execute `index_accounts`** to generate the required `account_index` output.
6. **Validate prerequisites** for `publish` using [reuse skill: inspect-and-validate-prerequisites] to ensure `account_index` is available.
7. **Publish** the worksheet when `account_index` is fully generated and no remaining work units are needed.

## Cautions
- Avoid using `expand_account` unless `source_rows` are explicitly missing (as per initial_observation).
- Work units are limited to 2, requiring precise operation sequencing (e.g., expand_account + index_accounts).
- Publication must only occur after `account_index` is fully generated to avoid task failure.
- If `dictionary_attached` is required for `index_accounts`, ensure it is present in `starting_stock` or generated via `load_dictionary` before proceeding.

Current observations and environment feedback always override this skill.