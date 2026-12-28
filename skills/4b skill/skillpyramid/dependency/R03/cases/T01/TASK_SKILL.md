# Generate Account Index

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a batch index linking source account codes to supplier record keys using the `index_accounts` tool, ensuring direct output generation and minimal tool usage.

## Possible Strategies
1. Directly apply the `index_accounts` tool to produce the required `account_index` output from the base worksheet.
2. Verify the presence of `account_index` via `inspect` before publication.
3. Use `publish` only when all required outputs are confirmed.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence to generate required outputs (e.g., `index_accounts` → `account_index`).
- **dependency-r03-r04**: Use `index_accounts` directly for `account_index` generation, as it is the only tool producing this output explicitly.
- **dependency-r03-r20**: Ensure required outputs (e.g., `account_index`) are explicitly present in the worksheet before publication.

## Execution Checklist
1. **Apply `index_accounts`**: Use the `index_accounts` tool to generate the `account_index` output. This is the only valid step for producing the required output.
2. **Verify `account_index`**: Use `inspect` to confirm `account_index` is present in the worksheet and meets deliverable criteria.
3. **Publish**: Submit the worksheet for delivery via `publish` only after `account_index` is confirmed.

## Cautions
- Avoid redundant expansions or mappings that could waste work units. The `index_accounts` tool is the only valid step for this task.
- Ensure no prior `account_index` exists in the worksheet, as reapplying `index_accounts` would void the candidate.
- Do not attempt alternative tools (e.g., `expand_account`, `map_lines`) as they do not generate `account_index` and may cause irreversible failures.

Current observations and environment feedback always override this skill.