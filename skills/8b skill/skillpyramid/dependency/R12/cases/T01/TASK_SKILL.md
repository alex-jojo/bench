# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the batch index linking source accounts to supplier record keys using the base worksheet and publish the result.

## Possible Strategies
Apply the `index_accounts` tool directly to the base worksheet since the required output `account_index` is explicitly requested and no intermediate expansions or mappings are needed for this deliverable.

## Retrieved Lessons
- **dependency-r12-r01**: Direct expansion and publication for account handoff (confirms that direct tool application suffices when the required output is available via a specific tool).
- **dependency-r12-r09**: Account index generation via period expansion (reinforces the need to ensure all prerequisites are met, but in this case, the direct tool application is sufficient).

## Execution Checklist
1. **Inspect** the worksheet to confirm `account_index` is not already available in `available_outputs`.
2. **Apply `index_accounts`** to the `base_worksheet` to produce `account_index`.
3. **Publish** the worksheet once `account_index` is confirmed as the available output.

## Cautions
- Assumes `index_accounts` is the correct tool for generating the required `account_index` output.
- No other processing steps are required, as the task explicitly requests the index without intermediate expansions or mappings.
- Verify that `base_worksheet` is present before applying `index_accounts`.

Current observations and environment feedback always override this skill.