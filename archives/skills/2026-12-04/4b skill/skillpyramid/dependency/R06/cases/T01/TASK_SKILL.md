# Deliver Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and publish the batch index linking source account codes to supplier record keys using the `index_accounts` tool.

## Possible Strategies
1. Apply `index_accounts` to the `base_worksheet` with the attached dictionary to generate `account_index`.
2. Verify `account_index` is present in `available_outputs`.
3. Publish the worksheet when the required output is confirmed.

## Retrieved Lessons
- **tool-based-output-publication**: Apply the tool (`index_accounts`) to generate the required output (`account_index`) and then publish.
- **dependency-r06-r04**: Directly applying `index_accounts` to the `base_worksheet` with `dictionary_attached` produces `account_index` without needing intermediate expansions.

## Execution Checklist
1. **Apply `index_accounts`**: Execute the `index_accounts` tool to generate the `account_index` output.
2. **Validate `account_index`**: Confirm the output is present in `available_outputs` and meets the deliverable’s criteria.
3. **Publish**: Submit the worksheet for delivery using `publish`, which succeeds if `account_index` is present.

## Cautions
- Ensure the `dictionary_attached` is already present (from starting stock) to avoid invalidating `index_accounts`.
- Do not apply conflicting operations (e.g., expansions) before publishing.
- Verify `account_index` is fully generated before publishing to prevent workflow failure.
- Publication is conditional on the presence of `account_index`, not on additional processing.

Current observations and environment feedback always override this skill.